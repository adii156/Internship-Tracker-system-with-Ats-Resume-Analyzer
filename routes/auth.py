from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user
from extensions import db, bcrypt   # ✅ IMPORT from extensions
from models.user import User

auth = Blueprint("auth", __name__)

# ======================
# REGISTER
# ======================
@auth.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash("Email already exists")
            return redirect(url_for("auth.register"))

        hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

        user = User(name=name, email=email, password=hashed_password)

        db.session.add(user)
        db.session.commit()

        flash("Registration successful. Please login.")
        return redirect(url_for("auth.login"))

    return render_template("register.html")


# ======================
# LOGIN
# ======================
@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and bcrypt.check_password_hash(user.password, password):
            login_user(user)

            if user.role == "admin":
                return redirect("/admin_dashboard")
            return redirect("/dashboard")

        flash("Invalid email or password")
        return redirect(url_for("auth.login"))

    return render_template("login.html")


# ======================
# LOGOUT
# ======================
@auth.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("auth.login"))
