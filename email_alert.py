
import smtplib
from email.mime.text import MIMEText
from db import DatabaseManager

def send_email_alert(threshold=5):
    db = DatabaseManager()
    weekly = db.fetch_weekly_summary()

    if weekly and weekly[-1][1] > threshold:
        message = f"Alert! Rush driving violations exceeded limit: {weekly[-1][1]} violations this week."
        msg = MIMEText(message)
        msg["Subject"] = "Rush Driving Alert"
        msg["From"] = "your_email@gmail.com"
        msg["To"] = "receiver_email@gmail.com"

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login("your_email@gmail.com", "your_app_password")
        server.sendmail("your_email@gmail.com", ["receiver_email@gmail.com"], msg.as_string())
        server.quit()
