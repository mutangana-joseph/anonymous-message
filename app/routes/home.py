from flask import Blueprint, render_template
from datetime import datetime

home_bp=Blueprint("home", __name__)
@home_bp.route("/home/")
@home_bp.route("/")
def home():
    year=datetime.now().strftime('%Y')
    return render_template("home.html", year=year)