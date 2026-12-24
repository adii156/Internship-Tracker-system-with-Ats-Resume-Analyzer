# Internship Tracker System with ATS Resume Analyzer

A web-based application developed using **Python and Flask** that helps students manage internship applications, track application progress, build resumes, and analyze resume compatibility using an ATS-based scoring system.

## Features

- **User Authentication:** Secure registration and login with password hashing.
- **Internship Management:** Add, edit, delete, and manage internship applications.
- **Application Tracking:** Track application statuses such as Applied, Online Assessment, Interview, Offer, and Rejected.
- **Dashboard:** View application statistics and progress.
- **Profile Management:** Manage personal information and profile details.
- **Resume Builder:** Create and generate professional resumes.
- **ATS Resume Analyzer:** Upload a PDF resume and receive an ATS score out of 100 with improvement suggestions.
- **PDF Processing:** Extract and generate resume content using PDF libraries.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Database | SQLite |
| ORM | Flask-SQLAlchemy |
| Authentication | Flask-Login, Flask-Bcrypt |
| Frontend | HTML, CSS, JavaScript, Bootstrap |
| PDF Processing | PyPDF2, ReportLab |
| Data Visualization | Chart.js |

## Project Structure

```text
Internship-Tracker-System/
│
├── models/
├── routes/
├── static/
│   └── style.css
├── templates/
├── app.py
├── config.py
├── extensions.py
├── create_db.py
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/adii156/Internship-Tracker-system-with-Ats-Resume-Analyzer.git
```

2. Navigate to the project directory:

```bash
cd Internship-Tracker-system-with-Ats-Resume-Analyzer
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create the database:

```bash
python create_db.py
```

5. Run the Flask application:

```bash
python app.py
```

6. Open your browser:

```text
http://127.0.0.1:5000/
```

## Project Purpose

This project was developed as an MCA academic project to simplify internship application management and help students improve their resumes through basic ATS-based analysis.

## Developer

**Aditya Shinde**

GitHub: https://github.com/adii156

Project Repository: https://github.com/adii156/Internship-Tracker-system-with-Ats-Resume-Analyzer
