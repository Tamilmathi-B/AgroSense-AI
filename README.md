# AgroSense AI — Smart Crop Spraying System

## Overview

AgroSense AI is a computer vision-based smart agriculture system designed to improve spraying efficiency and safety. The system detects humans and plants in real time and automatically adjusts spraying behavior based on plant density while ensuring human safety.

This project demonstrates the application of artificial intelligence in precision agriculture.

---

## Technologies Used

* Python
* OpenCV (Computer Vision)
* NumPy (Numerical Computing)

---

## Key Features

* Human detection for safety; spraying is immediately stopped when a person is detected
* Plant detection using HSV color segmentation
* Adaptive spray control based on plant density (low, medium, high)
* Tank level and battery level simulation
* Real-time visual feedback with detection and system status

---

## System Workflow

1. Capture live video from the camera
2. Detect humans using Haar Cascade classifier
3. Detect plants based on green color segmentation
4. Count detected plants
5. Apply decision logic to control spray intensity
6. Display system status, tank level, and battery level

---

## Installation and Setup

Install the required dependencies:
pip install -r requirements.txt

Run the application:
python agrosense.py

---

## Project Structure

AgroSense_prototype/
│── agrosense.py
│── requirements.txt
│── README.md

---

## Future Improvements

* Integration of deep learning models (e.g., YOLO) for accurate detection
* Real-time hardware implementation with sensors and actuators
* IoT-based monitoring and control system
* Improved plant classification and disease detection

---

## Author

Tamilmathi
