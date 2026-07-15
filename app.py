from datetime import date, datetime
from pathlib import Path
from flask import Flask, flash, jsonify, redirect, render_template, request, url_for
from config import Config
from models.patient import PatientRepository

app = Flask(__name__)
app.config.from_object(Config)
Path(app.config["UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)


def repo():
    return PatientRepository(app.config)


@app.context_processor
def inject_today():
    return {"today": date.today()}


@app.route("/")
def dashboard():
    return render_template("dashboard.html", metrics=repo().metrics(), recent=repo().list(limit=6))


@app.route("/patients")
def patients():
    return render_template("patients.html", patients=repo().list(search=request.args.get("q", "")), q=request.args.get("q", ""))


@app.route("/patients/add", methods=["GET", "POST"])
def add_patient():
    if request.method == "POST":
        try:
            repo().create(request.form)
            flash("Patient added successfully.", "success")
            return redirect(url_for("patients"))
        except Exception as exc:
            flash(f"Could not add patient: {exc}", "danger")
    return render_template("add_patient.html")


@app.route("/patients/<int:patient_id>/edit", methods=["GET", "POST"])
def edit_patient(patient_id):
    patient = repo().get(patient_id)
    if not patient:
        return render_template("404.html"), 404
    if request.method == "POST":
        try:
            repo().update(patient_id, request.form)
            flash("Patient record updated.", "success")
            return redirect(url_for("patients"))
        except Exception as exc:
            flash(f"Could not update patient: {exc}", "danger")
    return render_template("edit_patient.html", patient=patient)


@app.post("/patients/<int:patient_id>/delete")
def delete_patient(patient_id):
    repo().delete(patient_id)
    flash("Patient record removed.", "success")
    return redirect(url_for("patients"))


@app.route("/analytics")
def analytics():
    return render_template("analytics.html")


@app.route("/reports")
def reports():
    return render_template("reports.html", generated=datetime.now().strftime("%d %b %Y, %H:%M"))


@app.route("/profile")
def profile():
    return render_template("profile.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        flash("Demo login accepted. Connect your identity provider for production.", "info")
        return redirect(url_for("dashboard"))
    return render_template("login.html")


@app.route("/api/analytics/overview")
def analytics_overview():
    return jsonify(repo().analytics())


@app.errorhandler(404)
def not_found(_):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
