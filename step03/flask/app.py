# app.py - Medina Dog Grooming
from flask import Flask, render_template, request
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

# NEW: a second route. Visiting /about runs the about() function.
@app.route("/about")
def about():
    return render_template("about.html")

def main():
    app.run(debug=True)

if __name__ == "__main__":
    main()