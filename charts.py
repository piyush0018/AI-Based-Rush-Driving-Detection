import matplotlib.pyplot as plt
from db import DatabaseManager

def generate_motion_graph():
    db = DatabaseManager()
    data = db.fetch_all()

    if not data:
        print("No data available")
        return

    timestamps = [row[1] for row in data]
    scores = [row[2] for row in data]

    plt.figure(figsize=(10,5))
    plt.plot(timestamps, scores, marker='o')
    plt.xticks(rotation=45)
    plt.title("Motion Score Trend")
    plt.xlabel("Time")
    plt.ylabel("Motion Score")
    plt.tight_layout()
    plt.show()