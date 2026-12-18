from flask import Flask, render_template, request, redirect, url_for, session
import pandas as pd
import pickle

app = Flask(__name__)
app.secret_key = "secret123"

# Dummy users
USERS = {
    "admin@gmail.com": "admin123"
}

# Load ML model
with open("model/model.pkl", "rb") as f:
    model = pickle.load(f)

with open("model/columns.pkl", "rb") as f:
    columns = pickle.load(f)

@app.route("/")
def home():
    if "email" in session:
        return render_template("home.html")
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        if email in USERS and USERS[email] == password:
            session["email"] = email
            return redirect(url_for("home"))
        else:
            return "Invalid Credentials"

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("email", None)
    return redirect(url_for("login"))

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/predict", methods=["GET", "POST"])
def predict():
    if request.method == "POST":

        distance = float(request.form.get("distance"))
        weather = request.form.get("weather")
        traffic = request.form.get("traffic")
        time_of_day = request.form.get("time_of_day")
        vehicle_type = request.form.get("vehicle_type")
    

        input_data = pd.DataFrame([{
            "Distance_km": distance,
            "Weather_Rainy": 1 if weather == "Rainy" else 0,
            "Traffic_High": 1 if traffic == "High" else 0,
            "Time_of_Day_Evening": 1 if time_of_day == "Evening" else 0,
            "Vehicle_Type_Car": 1 if vehicle_type == "Car" else 0,
            
        }])

        input_data = input_data.reindex(columns=columns, fill_value=0)
        result = model.predict(input_data)[0]

        return render_template("predict.html", result=round(result, 2))

    return render_template("predict.html")


if __name__ == "__main__":
    app.run(debug=True)

