from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
from pathlib import Path
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-development-secret")
BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}
app.config["UPLOAD_FOLDER"] = str(UPLOAD_DIR)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

CROPS = {
    "rice": {"name": "Rice", "soil": "Clay or clay loam", "season": "Kharif / Rabi (with irrigation)", "note": "Needs reliable water; avoid waterlogging in unsuitable fields."},
    "maize": {"name": "Maize", "soil": "Well-drained loam", "season": "Kharif / Rabi", "note": "Needs good drainage and timely weed control."},
    "groundnut": {"name": "Groundnut", "soil": "Sandy loam", "season": "Kharif / Rabi", "note": "Avoid heavy waterlogged soils; ensure good drainage."},
    "chilli": {"name": "Chilli", "soil": "Well-drained loam", "season": "Kharif / Rabi", "note": "Monitor for pests and diseases regularly."},
    "cotton": {"name": "Cotton", "soil": "Deep black soil / loam", "season": "Kharif", "note": "Requires a suitable growing period and careful pest monitoring."},
    "tomato": {"name": "Tomato", "soil": "Well-drained loam", "season": "Multiple seasons where climate permits", "note": "Use staking where needed and avoid wetting foliage late in the day."}
}

MARKET_DEMO = [
    {"crop": "Paddy", "unit": "₹ / quintal", "price": "2,300", "status": "Demo value"},
    {"crop": "Maize", "unit": "₹ / quintal", "price": "2,150", "status": "Demo value"},
    {"crop": "Groundnut", "unit": "₹ / quintal", "price": "6,500", "status": "Demo value"},
    {"crop": "Chilli", "unit": "₹ / quintal", "price": "12,000", "status": "Demo value"},
    {"crop": "Cotton", "unit": "₹ / quintal", "price": "7,200", "status": "Demo value"},
]

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/")
def index():
    return render_template("index.html", market=MARKET_DEMO, year=datetime.now().year)

@app.route("/crop-advisor", methods=["GET", "POST"])
def crop_advisor():
    recommendation = None
    if request.method == "POST":
        soil = request.form.get("soil", "")
        season = request.form.get("season", "")
        water = request.form.get("water", "")
        # Transparent rule-based starter recommendations; not an agronomic diagnosis.
        if soil == "clay" and water in {"high", "medium"}:
            keys = ["rice", "maize"]
        elif soil == "black":
            keys = ["cotton", "maize"]
        elif soil == "sandy":
            keys = ["groundnut", "chilli"]
        else:
            keys = ["maize", "tomato", "groundnut"]
        recommendation = [CROPS[k] for k in keys]
        flash("These are preliminary suggestions. Confirm with your local agriculture officer and soil-test results.", "warning")
    return render_template("crop_advisor.html", recommendation=recommendation)

@app.route("/disease-check", methods=["GET", "POST"])
def disease_check():
    uploaded = None
    if request.method == "POST":
        photo = request.files.get("plant_photo")
        if not photo or photo.filename == "":
            flash("Please choose a plant photo first.", "error")
        elif not allowed_file(photo.filename):
            flash("Please upload a JPG, JPEG, PNG or WEBP image.", "error")
        else:
            safe_name = secure_filename(photo.filename)
            stamp = datetime.now().strftime("%Y%m%d%H%M%S")
            filename = f"{stamp}_{safe_name}"
            photo.save(UPLOAD_DIR / filename)
            uploaded = filename
            flash("Photo uploaded. This starter version stores the image but does not run an AI diagnosis yet.", "warning")
    return render_template("disease_check.html", uploaded=uploaded)

@app.route("/market")
def market():
    return render_template("market.html", market=MARKET_DEMO)

@app.route("/chat", methods=["GET", "POST"])
def chat():
    answer = None
    question = ""
    if request.method == "POST":
        question = request.form.get("question", "").strip()
        if question:
            answer = ("I can help with general farming information. Please share your crop, growth stage, symptoms, "
                      "soil type and recent watering details. For disease or pesticide decisions, verify with a "
                      "qualified local agriculture officer. This demo chatbot does not provide AI-generated diagnosis.")
    return render_template("chat.html", answer=answer, question=question)

@app.errorhandler(413)
def too_large(_error):
    flash("Image is too large. Maximum upload size is 5 MB.", "error")
    return redirect(url_for("disease_check"))

if __name__ == "__main__":
    app.run(debug=True)
