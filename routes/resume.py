from flask import Blueprint, render_template, request, send_file
from flask_login import login_required
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import io

resume = Blueprint("resume", __name__)

# ======================
# RESUME BUILDER
# ======================
@resume.route("/resume", methods=["GET", "POST"])
@login_required
def resume_builder():
    resume_data = None

    if request.method == "POST":
        resume_data = {
            "name": request.form.get("name"),
            "email": request.form.get("email"),
            "phone": request.form.get("phone"),
            "linkedin": request.form.get("linkedin"),
            "github": request.form.get("github"),
            "skills": request.form.get("skills"),
            "soft_skills": request.form.get("soft_skills"),
            "education": request.form.get("education"),
            "experience": request.form.get("experience"),
            "projects": request.form.get("projects"),
            "certifications": request.form.get("certifications"),
        }

    return render_template("resume_builder.html", resume=resume_data)


# ======================
# DOWNLOAD PDF
# ======================
@resume.route("/download_resume", methods=["POST"])
@login_required
def download_resume():

    print("✅ PDF route hit")  # Debug

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()

    content = []

    # GET DATA
    name = request.form.get("name")
    email = request.form.get("email")
    phone = request.form.get("phone")
    linkedin = request.form.get("linkedin")
    github = request.form.get("github")
    skills = request.form.get("skills")
    soft_skills = request.form.get("soft_skills")
    education = request.form.get("education")
    experience = request.form.get("experience")
    projects = request.form.get("projects")
    certifications = request.form.get("certifications")

    # BUILD PDF
    content.append(Paragraph(name or "", styles["Title"]))
    content.append(Spacer(1, 10))

    content.append(Paragraph(f"{email or ''} | {phone or ''}", styles["Normal"]))
    content.append(Paragraph(f"{linkedin or ''} | {github or ''}", styles["Normal"]))
    content.append(Spacer(1, 10))

    content.append(Paragraph("Technical Skills", styles["Heading2"]))
    content.append(Paragraph(skills or "", styles["Normal"]))

    content.append(Paragraph("Soft Skills", styles["Heading2"]))
    content.append(Paragraph(soft_skills or "", styles["Normal"]))

    content.append(Paragraph("Education", styles["Heading2"]))
    content.append(Paragraph(education or "", styles["Normal"]))

    content.append(Paragraph("Experience", styles["Heading2"]))
    content.append(Paragraph(experience or "", styles["Normal"]))

    content.append(Paragraph("Projects", styles["Heading2"]))
    content.append(Paragraph(projects or "", styles["Normal"]))

    content.append(Paragraph("Certifications", styles["Heading2"]))
    content.append(Paragraph(certifications or "", styles["Normal"]))

    # FINALIZE
    doc.build(content)
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="resume.pdf",
        mimetype="application/pdf"
    )
