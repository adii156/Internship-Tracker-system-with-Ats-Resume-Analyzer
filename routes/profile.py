from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user
from extensions import db
import os
from werkzeug.utils import secure_filename

profile = Blueprint("profile", __name__)

UPLOAD_FOLDER = "static/uploads"

@profile.route("/profile", methods=["GET", "POST"])
@login_required
def user_profile():
    if request.method == "POST":

        name = request.form.get("name")
        bio = request.form.get("bio")

        print("FORM DATA:", name, bio)  # DEBUG

        current_user.name = name
        current_user.bio = bio

        file = request.files.get("profile_pic")

        if file and file.filename != "":
            filename = secure_filename(file.filename)

            os.makedirs(UPLOAD_FOLDER, exist_ok=True)

            file_path = os.path.join(UPLOAD_FOLDER, filename)
            file.save(file_path)

            current_user.profile_pic = filename

        db.session.commit()

        print("SAVED:", current_user.name, current_user.bio)  # DEBUG

        return redirect(url_for("profile.user_profile"))

    return render_template("profile.html")
