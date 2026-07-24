# AI CCTV Surveillance System

## Project Description
The **AI CCTV Surveillance System** is an advanced deep‑learning security solution that monitors live video streams in real time and automatically detects potential threats such as fire, smoke, weapons, violence, person falls, and unauthorized intrusion.  By analysing each frame with a YOLOv8 model, the system generates instant alerts, reducing the need for continuous human monitoring and enabling faster emergency response.

## Tools & Technologies
- **Programming Language:** Python 3.11+
- **Deep Learning Framework:** YOLO (Ultralytics YOLOv8)
- **Computer Vision:** OpenCV
- **Deep Learning Library:** PyTorch
- **Data Processing:** NumPy
- **Visualization:** Matplotlib (used for optional plots, real‑time overlay via OpenCV)
- **IDE:** VS Code / Jupyter Notebook
- **Dataset Sources:** Custom dataset, Roboflow, Kaggle, COCO
- **Version Control:** Git & GitHub (optional)

## Methodology
1. **Requirement Analysis** – Identify need for automated threat detection.
2. **Data Collection & Annotation** – Gather public videos/images containing fire, smoke, weapons, etc., and label them.
3. **Pre‑processing** – Resize, normalise, augment frames for robust training.
4. **Model Development** – Train a YOLOv8 detector on the annotated data.
5. **System Integration** – Combine OpenCV video capture with the trained YOLO model, analyse events, and generate alerts.

## Project Modules
- **Video Capture Module** – Streams video from webcams, IP cams or files.
- **Data Pre‑processing Module** – Resizes & normalises frames before inference.
- **Object Detection Module** – Runs YOLO inference and returns class, confidence, and bounding‑box.
- **Event Detection Module** – Interprets detections to identify fire, smoke, weapons, falls, intrusion, etc.
- **Alert & Notification Module** – Logs events, prints console warnings, and emits audible beeps.
- **Visualization Module** – Displays live video with bounding boxes, confidence scores, FPS, and red overlay during threats.
- **Performance Evaluation Module** – Measures precision, recall, F1‑score, and inference speed.

## Summary
The system demonstrates how AI can automate surveillance, providing rapid detection of hazardous events across diverse environments such as offices, schools, hospitals, malls, airports, and smart cities.  It reduces manual monitoring workload, improves public safety, and showcases practical application of computer‑vision techniques in real‑world security deployments.

## Author
Moksh   
If you have any suggestions, feedback, or ideas for improvement, feel free to open an issue or connect with me.