import cv2
import numpy as np
import time
import os
import pyttsx3
from db import DatabaseManager

engine = pyttsx3.init()

class RushDrivingDetector:

    def __init__(self, alert_threshold=20):
        self.prev_gray = None
        self.alert_threshold = alert_threshold
        self.alert_triggered = False
        self.db = DatabaseManager()

    def estimate_speed(self, motion_score):
        return motion_score * 7.2  # calibrated multiplier

    def voice_alert(self):
        engine.say("Warning! Rash driving detected")
        engine.runAndWait()

    def save_snapshot(self, frame):
        os.makedirs("evidence", exist_ok=True)
        filename = f"evidence/violation_{int(time.time())}.jpg"
        cv2.imwrite(filename, frame)

    def process_frame(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        if self.prev_gray is None:
            self.prev_gray = gray
            return frame

        flow = cv2.calcOpticalFlowFarneback(
            self.prev_gray, gray, None, 0.5, 3, 15, 3, 5, 1.2, 0
        )

        mag, _ = cv2.cartToPolar(flow[..., 0], flow[..., 1])
        motion_score = np.mean(mag)
        speed = self.estimate_speed(motion_score)

        cv2.putText(frame, f"Motion: {motion_score:.2f}",
                    (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)

        cv2.putText(frame, f"Speed: {speed:.2f} km/h",
                    (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,0,0), 2)

        if motion_score > self.alert_threshold:
            cv2.putText(frame, "RASH DRIVING DETECTED!",
                        (50, 130), cv2.FONT_HERSHEY_SIMPLEX, 1,
                        (0,0,255), 3)

            if not self.alert_triggered:
                self.alert_triggered = True
                self.voice_alert()
                self.save_snapshot(frame)
                self.db.log_violation(motion_score)
        else:
            self.alert_triggered = False

        self.prev_gray = gray
        return frame