import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
from PIL import Image, ImageTk
from ultralytics import YOLO
import time
import os
import easyocr

class TrafficApp:
    def __init__(self, root): # init ဟု ပြင်ထားပါသည်
        self.root = root
        self.root.title("Automated Traffic Violation Detection System")
        self.root.geometry("1150x750")
        self.root.configure(bg="#1a1a1a")

        # Settings
        self.SPEED_LIMIT = 10
        self.SAVE_PATH = "captured_violations"
        if not os.path.exists(self.SAVE_PATH):
            os.makedirs(self.SAVE_PATH)

        # Load AI Models
        print("AI Models စတင်နေပြီ... ခဏစောင့်ပါ...")
        self.model = YOLO("yolov8n.pt")
        self.reader = easyocr.Reader(['en'])

        self.cap = None
        self.track_history = {}
        self.logged_ids = set()

        self.show_home_screen()

    def show_home_screen(self):
        self.home_frame = tk.Frame(self.root, bg="#1a1a1a")
        self.home_frame.pack(expand=True, fill="both")

        tk.Label(self.home_frame, text="Automated Traffic Violation Detection System",
                 font=("Arial", 25, "bold"), fg="#3498db", bg="#1a1a1a").pack(pady=(80, 40))

        tk.Button(self.home_frame, text="USE LAPTOP CAMERA", font=("Arial", 14, "bold"),
                  bg="#2ecc71", fg="white", width=30, height=2,
                  command=lambda: self.run_system(0)).pack(pady=10)

        tk.Button(self.home_frame, text="USE External Device", font=("Arial", 14, "bold"),
                  bg="#f1c40f", fg="black", width=30, height=2,
                  command=lambda: self.run_system(1)).pack(pady=10)

        tk.Button(self.home_frame, text="Start Video Inspection", font=("Arial", 14, "bold"),
                  bg="#3498db", fg="white", width=30, height=2,
                  command=self.start_video_file).pack(pady=10)

    def start_video_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Video files", "*.mp4 *.avi *.mov *.mkv")])
        if file_path:
            self.run_system(file_path)

    def run_system(self, source):
        if self.cap: self.cap.release()
        self.cap = cv2.VideoCapture(source)
        time.sleep(1)

        if self.cap.isOpened():
            self.home_frame.destroy()
            self.setup_camera_ui()
            self.update_frame()
        else:
            messagebox.showerror("Error", f"Camera ({source}) ကို ဖွင့်၍မရပါ။ \nIriun သို့မဟုတ် ကင်မရာချိတ်ဆက်မှုကို စစ်ဆေးပါ။")

    def setup_camera_ui(self):
        self.main_frame = tk.Frame(self.root, bg="#1a1a1a")
        self.main_frame.pack(expand=True, fill="both")

        self.video_label = tk.Label(self.main_frame, bg="black", width=700, height=500)
        self.video_label.pack(side="left", padx=10, pady=10)

        self.info_panel = tk.Frame(self.main_frame, bg="#2c3e50")
        self.info_panel.pack(side="right", fill="both", padx=10, pady=10, expand=True)

        tk.Button(self.info_panel, text="BACK TO HOME", bg="#e74c3c", fg="white",
                  command=self.back_to_home).pack(fill="x", pady=5)

        self.data_box = tk.Text(self.info_panel, width=45, height=30, font=("Courier", 10))
        self.data_box.pack(padx=10, pady=10)
        self.data_box.insert("1.0", f"{'Time':<10} | {'ID':<4} | {'Speed':<8} | {'Plate'}\n" + "-" * 45 + "\n")

    def back_to_home(self):
        if self.cap: self.cap.release()
        self.main_frame.destroy()
        self.show_home_screen()

    def update_frame(self):
        if self.cap is not None and self.cap.isOpened():
            ret, frame = self.cap.read()
            if ret and frame is not None:
                display_frame = cv2.resize(frame, (700, 500))
                results = self.model.track(display_frame, persist=True, verbose=False)

                cv2.line(display_frame, (0, 250), (700, 250), (255, 255, 0), 2)
                cv2.line(display_frame, (0, 400), (700, 400), (0, 0, 255), 2)
                if results[0].boxes is not None and results[0].boxes.id is not None:
                    boxes = results[0].boxes.xyxy.cpu().numpy()
                    track_ids = results[0].boxes.id.int().cpu().tolist()

                    for box, track_id in zip(boxes, track_ids):
                        x1, y1, x2, y2 = box
                        center_y = (y1 + y2) / 2

                        if center_y > 250 and track_id not in self.track_history:
                            self.track_history[track_id] = time.time()

                        elif center_y > 400 and track_id in self.track_history and track_id not in self.logged_ids:
                            duration = time.time() - self.track_history[track_id]
                            if duration > 0.1:
                                speed = round((10 * 3.6) / duration, 1)

                                if speed > self.SPEED_LIMIT:
                                    # ၁။ ကားပုံကို ဖြတ်ယူခြင်း
                                    car_crop = display_frame[int(y1):int(y2), int(x1):int(x2)]
                                    plate_text = "Scanning..."

                                    try:
                                        h, w = car_crop.shape[:2]
                                        # ၂။ နံပါတ်ပြားနေရာကို ပိုတိကျအောင် (အောက်ခြေ ၄၀%) ကို ဖြတ်ယူခြင်း
                                        plate_region = car_crop[int(h * 0.6):h, 0:w]

                                        # ၃။ Image Enhancement (OCR ဖတ်ရလွယ်အောင် လုပ်ခြင်း)
                                        # Resolution ကို ၂ ဆပဲ ချဲ့ပါမယ် (အရမ်းချဲ့ရင် ဝါးသွားတတ်လို့ပါ)
                                        plate_zoom = cv2.resize(plate_region, None, fx=2, fy=2,
                                                                interpolation=cv2.INTER_LINEAR)
                                        gray = cv2.cvtColor(plate_zoom, cv2.COLOR_BGR2GRAY)

                                        # ၄။ OCR ဖတ်ခြင်း (Filtering အကုန်ဖြုတ်ထားပါသည်)
                                        ocr_res = self.reader.readtext(gray, detail=0)

                                        if ocr_res:
                                            # တွေ့သမျှ စာသားအားလုံးကို ပြပေးပါမည်
                                            plate_text = " ".join(ocr_res)
                                        else:
                                            # အပေါ်ကမရရင် မူရင်းကားပုံနဲ့ တစ်ခါထပ်စမ်းပါမည်
                                            fallback = self.reader.readtext(car_crop, detail=0)
                                            plate_text = fallback[0] if fallback else "N/A"
                                    except:
                                        plate_text = "Error"


                                    # Save & Log
                                    timestamp = time.strftime("%H%M%S")
                                    cv2.imwrite(f"{self.SAVE_PATH}/ID_{track_id}_{speed}kmh_{timestamp}.jpg",
                                                display_frame)
                                    self.data_box.insert("3.0",
                                                         f"{time.strftime('%H:%M:%S'):<10} | {track_id:<4} | {speed:<8} | {plate_text}\n")
                                    self.logged_ids.add(track_id)

                                    cv2.rectangle(display_frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 0, 255), 2)
                                    cv2.putText(display_frame, f"ID:{track_id} {speed}kmh", (int(x1), int(y1) - 10),
                                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)

                    # --- ဤစာကြောင်းများသည် loop အပြင်ဘက်တွင် ရှိရပါမည် ---
                img = Image.fromarray(cv2.cvtColor(display_frame, cv2.COLOR_BGR2RGB))
                imgtk = ImageTk.PhotoImage(image=img)
                self.video_label.imgtk = imgtk
                self.video_label.configure(image=imgtk)
                self.root.after(10, self.update_frame)
            else:
                self.back_to_home()

if __name__ == "__main__":
    root = tk.Tk()
app = TrafficApp(root)
root.mainloop()