from flask import Blueprint, render_template, redirect, url_for, request
from flask_login import login_required, current_user
from datetime import datetime
from extensions import db
from models.application import Application
import os
from werkzeug.utils import secure_filename

applications = Blueprint("applications", __name__)

UPLOAD_FOLDER = "static/uploads"

# =========================
# ADD APPLICATION
# =========================
@applications.route("/add", methods=["GET", "POST"])
@login_required
def add_application():
    if request.method == "POST":

        # ✅ HANDLE FILE UPLOAD
        file = request.files.get("resume")
        filename = None

        if file and file.filename != "":
            filename = secure_filename(file.filename)

            os.makedirs(UPLOAD_FOLDER, exist_ok=True)
            file.save(os.path.join(UPLOAD_FOLDER, filename))

        # ✅ HANDLE DATE FROM FORM (CALENDAR)
        date_str = request.form.get("applied_date")

        if date_str:
            applied_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        else:
            applied_date = datetime.today().date()  # fallback

        # ✅ SAVE DATA
        app = Application(
            company=request.form["company"],
            role=request.form["role"],
            status=request.form["status"],
            notes=request.form.get("notes", ""),
            applied_date=applied_date,   # 🔥 UPDATED
            user_id=current_user.id,
            resume=filename
        )

        db.session.add(app)
        db.session.commit()

        return redirect(url_for("dashboard"))

    return render_template("add_application.html")


# =========================
# EDIT APPLICATION
# =========================
@applications.route("/edit/<int:id>", methods=["GET", "POST"])
@login_required
def edit_application(id):
    app = Application.query.get_or_404(id)

    if app.user_id != current_user.id:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        app.company = request.form["company"]
        app.role = request.form["role"]
        app.status = request.form["status"]
        app.notes = request.form["notes"]

        # ✅ UPDATE DATE ALSO
        date_str = request.form.get("applied_date")
        if date_str:
            app.applied_date = datetime.strptime(date_str, "%Y-%m-%d").date()

        db.session.commit()
        return redirect(url_for("dashboard"))

    return render_template("edit_application.html", application=app)


# =========================
# DELETE APPLICATION
# =========================
@applications.route("/delete/<int:id>")
@login_required
def delete_application(id):
    app = Application.query.get_or_404(id)

    if app.user_id == current_user.id:
        db.session.delete(app)
        db.session.commit()

    return redirect(url_for("dashboard"))
