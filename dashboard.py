import tkinter as tk
import pandas as pd
from db import DatabaseManager
from charts import generate_motion_graph

def open_dashboard():
    db = DatabaseManager()
    data = db.fetch_all()

    root = tk.Tk()
    root.title("Driving Dashboard")
    root.geometry("800x500")

    tk.Label(root, text="Violation Dashboard",
             font=("Arial", 18, "bold")).pack(pady=10)

    df = pd.DataFrame(data, columns=["ID","Time","Motion"])

    text = tk.Text(root, width=90, height=15)
    text.pack()
    text.insert(tk.END, df.to_string(index=False))

    summary = db.fetch_daily_summary()
    text.insert(tk.END, "\n\nDaily Summary:\n")
    for day, count in summary:
        text.insert(tk.END, f"{day} → {count} violations\n")

    tk.Button(root, text="Show Graph",
              command=generate_motion_graph).pack(pady=10)

    root.mainloop()