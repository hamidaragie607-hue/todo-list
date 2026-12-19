from flask import Flask, render_template, request
from logic import calculate_score, get_message
import json
from datetime import date
from logic import parse_duration


app = Flask(__name__)

categories = ["Faith", "Learning", "Career", "Body", "Off time", "Sleep"]


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]
        done = int(request.form["done"])
        total = int(request.form["total"])
        prayers_planned = int(request.form["prayers_planned"])
        improve = request.form["improve"]
        plan = []
        for category in categories:
            activity = request.form[f"activity_{category}"]
            hours = parse_duration(request.form[f"time_{category}"])
            plan.append(
                {"category": category, "activity": activity, "hours": hours})
        score = calculate_score(done, total)
        message = get_message(score, name)
        today = {
            "date": str(date.today()),
            "name": name,
            "score": score,
            "plan": plan,
            "prayers_planned": prayers_planned,
            "improve": improve
        }
        try:
            with open("days.json", "r") as file:
                days = json.load(file)
        except FileNotFoundError:
            days = []
        if len(days) > 0 and days[-1]["date"] == today["date"]:
            days[-1] = today
        else:
            days.append(today)
        with open("days.json", "w") as file:
            json.dump(days, file, indent=4)
    else:
        message = "Fill the form to see your result"

    return render_template("index.html", message=message, categories=categories)


@app.route("/evening", methods=["GET", "POST"])
def evening():
    with open("days.json", "r") as file:
        days = json.load(file)
    today = days[-1]
    if request.method == "POST":
        prayers_done = int(request.form["prayers_done"])
        done = 0
        forgot = []
        for index, item in enumerate(today["plan"]):
            if f"done_{index}" in request.form:
                done += 1
            else:
                forgot.append(item["activity"])
        score = calculate_score(done, len(today["plan"]))
        message = get_message(score, today["name"])
        today["score"] = score
        today["forgot"] = forgot
        today["prayers_done"] = prayers_done
        with open("days.json", "w") as file:
            json.dump(days, file, indent=4)
            missed = max(0, today["prayers_planned"] - prayers_done)
        return render_template("result.html", today=today, message=message, missed=missed)


if __name__ == "__main__":
    app.run(debug=True)
