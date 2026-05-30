from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/appointment", methods=["POST"])
def appointment():
    name = request.form.get("name")
    email = request.form.get("email")
    doctor = request.form.get("doctor")
    date = request.form.get("date")

    return render_template("appoinment.html",
                           name=name,
                           email=email,
                           doctor=doctor,
                           date=date)

if __name__ == "__main__":
    app.run(debug=True)