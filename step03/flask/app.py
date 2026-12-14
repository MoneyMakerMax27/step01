# app.py - Medina Dog Grooming (end of Day 1)
from flask import Flask, render_template, request
app = Flask(__name__)

@app.route("/")
def home():
    pet = request.args.get("pet", "friend")
    return render_template("home.html", pet=pet)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/checkin")
def checkin():
    return render_template("checkin.html")

@app.route("/thanks")
def thanks():
    owner = request.args.get("owner")
    pet = request.args.get("pet")
    return render_template("thanks.html", owner=owner, pet=pet)

def main():
    app.run(debug=True)

if __name__ == "__main__":
    main()