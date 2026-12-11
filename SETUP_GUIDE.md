# Setup Guide

## Important

This guide is based on the submitted project report. The source code and dependency files were not supplied for this documentation task, so the exact installation commands and application launch command cannot be confirmed. Use the project group's original source files and dependency list if available.

## Requirements stated in the report

### Software

- Windows 10/11 or Linux (Ubuntu recommended)
- Python 3.8 or higher
- Ultralytics (YOLOv8)
- EasyOCR
- OpenCV
- Tkinter
- PyTorch
- Pillow (PIL)

The report states that Python 3.11.9 was used for development.

### Hardware

The report recommends:
- Intel Core i5 (8th generation) or equivalent, quad-core minimum
- 8 GB RAM minimum; 16 GB recommended
- NVIDIA GTX 1050 or higher GPU (optional, recommended for CUDA acceleration)
- 720p/1080p webcam or smartphone camera (the report mentions Iriun Webcam)
- At least 2 GB free storage for the Python environment and AI models

These are the report's stated requirements, not independently tested minimum specifications.

## Installation outline

1. Obtain the complete project source folder from the project group.
2. Install Python 3.11.9, or another compatible Python version supported by the actual source code.
3. Create and activate a virtual environment.
4. Install the exact dependencies listed in the project's `requirements.txt`, if one exists.
5. Ensure the PyTorch installation matches the computer's CPU/GPU and CUDA configuration.
6. Confirm that the required YOLOv8 model weights are present or that the application can obtain them.
7. Configure the camera/video input and the real-world distance used for speed estimation.
8. Run the application's documented entry-point script.

## Example virtual-environment commands

These commands create an isolated Python environment. They do not install or launch this specific application.

### Windows (PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
```

### Linux (Ubuntu)

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python --version
```

## Dependency installation

If the project includes a `requirements.txt`, use the following after activating the environment:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If no dependency file exists, obtain the exact package list and versions from the developers before installing. Do not assume that installing the latest versions of every library will reproduce the original environment. PyTorch installation in particular should be selected for the target hardware and CUDA support.

## Configuration to confirm

Before running the system, confirm these settings from the source code or project group:

- Application entry-point Python file.
- YOLOv8 model weights and their expected path.
- Camera index, IP-camera URL, or video-file path.
- Entry and exit line coordinates.
- Real-world distance between the two reference lines.
- Speed limit and speed units.
- Output directory for violation images and logs.
- Whether any additional configuration files or environment variables are required.

## Running the application

The submitted report does not name the main Python file or provide a run command. Once the entry point has been confirmed, run it from the activated virtual environment, for example:

```bash
python <confirmed-entry-point>.py
```

Replace the placeholder with the actual filename. This is an example command pattern, not a verified command for this project.

## Troubleshooting notes

- **Tkinter unavailable:** On some Linux distributions, Tkinter may need to be installed through the operating system's package manager.
- **PyTorch/CUDA errors:** Check that the installed PyTorch build is compatible with the GPU driver and CUDA setup; CPU execution may be an alternative if supported.
- **Camera not detected:** Check camera permissions, device selection, and whether another application is using the camera.
- **OCR is inaccurate:** Check plate-image crop quality, lighting, focus, and preprocessing.
- **Speed estimates are unrealistic:** Verify the camera position, reference-line coordinates, frame rate, speed units, and the calibrated real-world distance between lines.

## Before publishing to GitHub

- Remove personal or private video footage and license plate data unless you have permission to publish it.
- Do not commit API keys, credentials, or private camera URLs if any are present in the source.
- Exclude virtual environments, cache folders, generated output images, and large model-weight files unless you have a clear reason and permission to include them.
- Add a `requirements.txt` and exact run instructions only after checking the source project.
