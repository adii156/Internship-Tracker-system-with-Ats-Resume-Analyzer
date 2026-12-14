from flask import Flask, render_template, request, redirect
from extensions import db, login_manager
from flask_login import login_required, current_user
from config import Config
import PyPDF2

from models.user import User
from models.application import Application


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # ======================
    # INIT EXTENSIONS
    # ======================
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    # ======================
    # USER LOADER
    # ======================
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # ======================
    # BLUEPRINTS
    # ======================
    from routes.auth import auth
    app.register_blueprint(auth)

    from routes.applications import applications
    app.register_blueprint(applications)

    from routes.profile import profile
    app.register_blueprint(profile)

    from routes.resume import resume
    app.register_blueprint(resume)

    # ======================
    # HOME
    # ======================
    @app.route("/")
    def home():
        return render_template("index.html")

    # ======================
    # USER DASHBOARD
    # ======================
    @app.route("/dashboard")
    @login_required
    def dashboard():

        search = request.args.get("search", "")
        status_filter = request.args.get("status", "")
        sort = request.args.get("sort", "newest")

        query = Application.query.filter_by(user_id=current_user.id)

        if search:
            query = query.filter(
                (Application.role.ilike(f"%{search}%")) |
                (Application.company.ilike(f"%{search}%"))
            )

        if status_filter:
            query = query.filter(Application.status == status_filter)

        if sort == "oldest":
            query = query.order_by(Application.applied_date.asc())
        else:
            query = query.order_by(Application.applied_date.desc())

        apps = query.all()

        stats = {
            "Applied": 0,
            "OA": 0,
            "Interview": 0,
            "Offer": 0,
            "Rejected": 0
        }

        for app_item in apps:
            if app_item.status in stats:
                stats[app_item.status] += 1

        total_apps = len(apps)
        success_rate = int((stats["Offer"] / total_apps) * 100) if total_apps > 0 else 0

        return render_template(
            "dashboard.html",
            applications=apps,
            stats=stats,
            search=search,
            status_filter=status_filter,
            sort=sort,
            success_rate=success_rate
        )

    # ======================
    # ADMIN DASHBOARD (FIXED)
    # ======================
    @app.route("/admin_dashboard")
    @login_required
    def admin_dashboard():

        if current_user.role != "admin":
            return redirect("/dashboard")

        # ALL USERS (even no internship)
        users = User.query.all()

        # USERS WITH APPLICATIONS
        data = db.session.query(User, Application)\
            .join(Application, User.id == Application.user_id)\
            .all()

        return render_template(
            "admin_dashboard.html",
            users=users,
            data=data
        )

    # ======================
    # DELETE USER (ADMIN ONLY)
    # ======================
    @app.route("/admin/delete_user/<int:user_id>")
    @login_required
    def delete_user(user_id):

        if current_user.role != "admin":
            return redirect("/dashboard")

        user = User.query.get(user_id)

        if user and user.role != "admin":
            db.session.delete(user)
            db.session.commit()

        return redirect("/admin_dashboard")

    # ======================
    # ATS CHECKER
    # ======================
    @app.route("/ats-check", methods=["POST"])
    @login_required
    def ats_check():

        file = request.files.get("resume_file")
        resume_text = ""

        if file and file.filename.endswith(".pdf"):
            pdf_reader = PyPDF2.PdfReader(file)

            for page in pdf_reader.pages:
                resume_text += page.extract_text() or ""

        resume_text = resume_text.lower()

        score = 0
        suggestions = []

        sections = {
            "experience": "experience" in resume_text,
            "education": "education" in resume_text,
            "skills": "skills" in resume_text,
            "projects": "project" in resume_text,
            "summary": "summary" in resume_text or "profile" in resume_text
        }

        for sec, exists in sections.items():
            if exists:
                score += 15
            else:
                suggestions.append(f"Add {sec} section")

        keywords = [
            "python", "flask", "sql", "mysql", "javascript",
            "html", "css", "api", "git", "react",
            "django", "docker", "machine learning"
        ]

        keyword_hits = sum(1 for k in keywords if k in resume_text)
        score += keyword_hits * 3

        if keyword_hits < 4:
            suggestions.append("Add more technical keywords")

        word_count = len(resume_text.split())

        if word_count < 200:
            suggestions.append("Resume too short")
        elif word_count > 1200:
            suggestions.append("Resume too long")
        else:
            score += 10

        if "@" not in resume_text:
            suggestions.append("Add email/contact details")
        else:
            score += 5

        final_score = min(score, 100)

        apps = Application.query.filter_by(user_id=current_user.id).all()

        stats = {"Applied": 0, "OA": 0, "Interview": 0, "Offer": 0, "Rejected": 0}

        for a in apps:
            if a.status in stats:
                stats[a.status] += 1

        total = len(apps)
        success_rate = int((stats["Offer"] / total) * 100) if total > 0 else 0

        return render_template(
            "dashboard.html",
            applications=apps,
            stats=stats,
            success_rate=success_rate,
            ats_score=final_score,
            ats_suggestions=suggestions
        )

    return app


# ======================
# RUN APP
# ======================
app = create_app()

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)