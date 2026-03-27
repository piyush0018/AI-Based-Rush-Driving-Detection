# 🚗 AI-Based Rush Driving Detection System

## 📌 Project Overview

The **Rush Driving Detection System** is a real-time computer vision-based application that detects rash or aggressive driving behavior using a webcam. It analyzes motion between frames, estimates speed, and triggers alerts when unsafe driving is detected.

---

## 🎯 Features

* 🎥 Real-time video processing using webcam
* 📈 Motion-based speed estimation
* ⚠️ On-screen rash driving warning
* 🔊 Voice alert system
* 📸 Automatic snapshot capture (evidence)
* 🗄️ SQLite database logging
* 📊 Dashboard for viewing violations
* 📉 Graph visualization of motion trends

---

## 🛠️ Technologies Used

* Python
* OpenCV
* NumPy
* Matplotlib
* Pandas
* Tkinter
* SQLite
* pyttsx3 (Text-to-Speech)

---

## 📁 Project Structure

```
rush_driving_system/
│
├── main.py                # Main application entry
├── detector.py            # Core detection logic
├── db.py                  # Database management
├── dashboard.py           # GUI dashboard
├── charts.py              # Graph visualization
├── popup.py               # Alert popup (optional)
├── email_alert.py         # Email alerts (optional)
├── requirements.txt       # Dependencies
├── evidence/              # Saved violation images
└── database/              # SQLite database
```

---

## ⚙️ Installation & Setup

### 1. Clone or Download Project

Download and extract the ZIP file.

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Project

```bash
python main.py
```

---

## ▶️ Usage Instructions

* Press **D** → Open Dashboard
* Press **Q** → Quit Application
* System automatically:

  * Detects motion
  * Estimates speed
  * Logs violations
  * Saves evidence images

---

## 🧠 How It Works

1. Captures live video using webcam
2. Converts frames to grayscale
3. Uses Optical Flow to calculate motion
4. Computes motion score
5. Converts motion → approximate speed
6. If threshold exceeded:

   * Displays warning
   * Plays voice alert
   * Saves snapshot
   * Logs data into database

---

## 📊 Dashboard

* Displays all violations
* Shows timestamps and motion scores
* Includes graph visualization

---

## 🚨 Alerts System

* On-screen warning message
* Voice alert notification
* Optional email alert support

---

## 📌 Future Enhancements

* 🚗 AI-based vehicle detection (YOLOv8)
* 🔢 Number plate recognition
* 🌐 Web dashboard (Flask)
* 📍 GPS tracking integration
* 📱 Mobile app integration
* ☁️ Cloud storage

---

## ⚠️ Limitations

* Speed estimation is approximate
* Depends on camera quality
* Works best in stable lighting conditions


## 📄 License

This project is for educational purposes only.

---
