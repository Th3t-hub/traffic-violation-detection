# Automated Traffic Violation Detection System

A computer-vision-based traffic monitoring project developed for **CS-4113 (Computer Vision)** at the **University of Computer Studies (Pathein)**, Fourth Year (Semester VII), 2025–2026 academic year.

The system is designed to detect speeding vehicles from video input, estimate their speed using virtual reference lines, recognize license plate text, and save evidence of detected violations.

## Project overview

The application combines object detection, vehicle tracking, speed estimation, and optical character recognition (OCR) in a desktop monitoring workflow.

### Main capabilities described in the project report

- Detects vehicles in video using **YOLOv8 (Ultralytics)**.
- Tracks detected vehicles with persistent IDs.
- Estimates vehicle speed from the time taken to cross two virtual reference lines.
- Checks calculated speed against a configured speed limit.
- Captures and crops license plate images for vehicles identified as speeding.
- Uses **EasyOCR** to extract license plate characters.
- Applies grayscale conversion and bicubic interpolation to plate images before OCR.
- Provides a **Tkinter** graphical interface for selecting a camera/video source and monitoring activity.
- Displays a live data log containing vehicle ID, speed, and plate information.
- Saves timestamped violation evidence images in JPG format.

## Technology stack

| Technology | Purpose |
|---|---|
| Python 3.11.9 | Main programming language (as stated in the report) |
| YOLOv8 / Ultralytics | Vehicle detection and tracking |
| OpenCV | Video processing and image manipulation |
| EasyOCR | License plate text recognition |
| PyTorch | Deep-learning backend |
| Tkinter | Desktop graphical user interface |

The report also lists Pillow (PIL) in its software requirements.

## System workflow

1. Select an input source: integrated webcam, external/IP or mobile camera, or a prerecorded MP4/AVI video.
2. Process video frames using YOLOv8 to detect vehicles.
3. Track vehicles and maintain an ID for each detected vehicle.
4. Detect when a vehicle crosses the entry and exit reference lines.
5. Calculate the elapsed time and estimate speed using the configured real-world distance between the lines.
6. Compare the estimated speed with the speed limit.
7. For a speeding vehicle, capture the event and process the cropped license plate with EasyOCR.
8. Display the event in the monitoring log and save timestamped evidence images.

## Screenshots

The submitted report contains interface screenshots:
- **Page 7:** Home page with options for laptop camera, external device, and video inspection.
- **Page 8:** Monitoring dashboard showing a video feed, reference lines, and a data-log panel.
- **Page 9:** Example of saved violation images and the output directory.

Add separate screenshots here if you have original, higher-resolution images.

## Academic information

- **University:** University of Computer Studies (Pathein)
- **Academic year:** 2025–2026
- **Year / semester:** Fourth Year, Semester VII
- **Course:** CS-4113 (Computer Vision)
- **Group:** Group IX
- **Supervisor:** Dr. Ei Ei Moe, Associate Professor
- **Group leader:** Mg Bhone Thant Nay

### Group members

- Mg Bhone Thant Nay (Leader) — VIICS-67
- Ma Shwe Sin Theet Min — VIICS-70
- Ma Thain Mawe Kabyar — VIICS-77
- Ma Hnin Thawtar Htun — VIICS-78
- Ma Nu Nandar Hlaing — VIICS-83
- Ma Thet Htar Moe Myint — VIICS-90
- Ma Hnin Hsu Mon — VIICS-91
- Ma Saung Wutyi Htun — VIICS-92

## Limitations and verification notes

This documentation was prepared from the project report, not from the application source code. The following details are therefore **not independently verified**:

- Exact Python package versions and the complete dependency list.
- The actual project folder/file structure and entry-point script.
- Whether a `requirements.txt` file is available.
- Exact camera configuration, calibration values, and speed-limit settings.
- Whether violation records are stored in a database. The report describes a local file-management structure and saved evidence images, but does not identify a database engine or schema.
- Exact commands needed to install and run the application.

The report specifies a physical distance between the virtual reference lines as a fixed constant, but does not provide its value. Accurate real-world speed estimation depends on correct camera setup and calibration.

## Future improvements

The report suggests extending detection to red-light violations, illegal lane changes, improper turns, and parking violations; improving performance in poor lighting and heavy traffic; integrating with traffic-management or law-enforcement databases; and deploying to edge or cloud platforms.

## License

No license was specified in the submitted project report. Add a license only after the project group has agreed on the terms.
