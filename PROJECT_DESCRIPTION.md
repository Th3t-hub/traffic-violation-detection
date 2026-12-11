# Project Description

## Automated Traffic Violation Detection System

### Summary

The Automated Traffic Violation Detection System is a computer vision project intended to automate the detection and documentation of speeding vehicles. It processes camera feeds or prerecorded video, identifies and tracks vehicles, estimates their speed, and uses optical character recognition to extract license plate information when a vehicle exceeds the configured speed limit.

The project was submitted for CS-4113 (Computer Vision), Fourth Year (Semester VII), at the University of Computer Studies (Pathein), during the 2025–2026 academic year.

## Problem addressed

Traditional traffic monitoring can require continuous human observation and may be affected by fatigue, workload, and human error. The project explores how computer vision and deep learning can support more continuous vehicle monitoring and automated evidence collection.

## Objectives

- Automatically identify vehicles exceeding a speed limit.
- Recognize and extract license plate numbers using image-processing and OCR techniques.
- Store violation information for monitoring and reporting.
- Reduce manual effort in traffic monitoring.
- Support road safety and traffic-law enforcement.

## Technical approach

### 1. Vehicle detection and tracking

The report identifies YOLOv8 as the object-detection model. Persistent tracking assigns a unique ID to each detected vehicle so that its movement can be followed across video frames.

### 2. Speed estimation

Two virtual reference lines are placed at predefined frame coordinates. The report describes an entry line and an exit line; when a vehicle crosses each line, the system records timestamps. It estimates speed using the distance between the lines divided by the elapsed time.

The monitoring-dashboard description gives example vertical coordinates of Y=250 and Y=400. The real-world distance represented by the lines must be configured appropriately; the report does not state its numerical value.

### 3. License plate recognition

When a vehicle is identified as speeding, the system captures and crops its license plate. EasyOCR is used to convert the plate image into machine-readable text.

### 4. Image preprocessing

The report identifies two preprocessing operations:
- Grayscale conversion, to represent the image using intensity information.
- Bicubic interpolation, to enlarge the cropped plate image and improve character visibility.

### 5. User interface and evidence storage

A Tkinter desktop interface provides camera/video source selection and a monitoring dashboard. The report describes a live data log and a dynamically generated directory containing timestamped JPG evidence images.

## Technologies

- Python 3.11.9
- YOLOv8 (Ultralytics)
- OpenCV
- EasyOCR
- PyTorch
- Tkinter
- Pillow (listed in the requirements section)

## Input sources

The report describes support for:
- Integrated webcams
- External or IP cameras
- Mobile camera input through Iriun Webcam
- Prerecorded MP4 and AVI video files

## Evidence in the submitted report

- Page 7: Home screen showing camera and video-inspection choices.
- Page 8: Live monitoring dashboard with vehicle video, virtual lines, and a data log.
- Page 9: Example output showing saved violation images.

## Scope and caveats

This description reflects the submitted academic report. It does not independently confirm implementation details from source code. In particular, the report does not provide the exact package versions, code entry point, database engine/schema, calibration distance, or tested run commands.

The system should be treated as an academic prototype unless its accuracy, camera calibration, environmental robustness, and operational/legal requirements have been independently validated.
