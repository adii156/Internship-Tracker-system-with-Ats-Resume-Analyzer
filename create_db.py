from app import create_app
from extensions import db

app = create_app()

with app.app_context():

    # ✅ Only existing models
    import models.user
    import models.application

    print("TABLES FOUND:", db.metadata.tables.keys())

    db.create_all()

    print("Database created successfully!")