import csv
from pathlib import Path

from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

CSV_FILE = Path(__file__).resolve().parent / "rainfall.csv"
COLUMNS = ["date_record", "village", "rainfall_mm", "tank_capacity", "current_storage", "crop_name"]


def ensure_csv_exists():
    if not CSV_FILE.exists():
        with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(COLUMNS)


def load_records():
    ensure_csv_exists()
    return pd.read_csv(CSV_FILE)


def append_record(values):
    ensure_csv_exists()
    with CSV_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(values)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/add", methods=["GET", "POST"])
def add_data():
    if request.method == "POST":
        values = [
            request.form["date"],
            request.form["village"],
            request.form["rainfall"],
            request.form["tank"],
            request.form["storage"],
            request.form["crop"],
        ]
        append_record(values)
        return "Data Added Successfully"

    return render_template("add_data.html")


@app.route("/report")
def report():
    df = load_records()

    if df.empty:
        total_rain = 0
        suggestion = "No rainfall data available yet."
    else:
        total_rain = float(df["rainfall_mm"].sum())
        suggestion = "Enough water available. Reduce irrigation." if total_rain > 500 else "Additional irrigation required."

    return render_template(
        "report.html",
        tables=df.to_html(classes="table", index=False),
        total=round(total_rain, 2),
        suggestion=suggestion,
    )


if __name__ == "__main__":
    app.run(debug=True)