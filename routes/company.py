from flask import Blueprint, request, jsonify


company_bp = Blueprint('company', __name__)

@company_bp.route('/add_company', methods=['POST'])
def add_company():
    data = request.json

    company = Company(
        name=data['name'],
        location=data.get('location'),
        website=data.get('website')
    )

    db.session.add(company)
    db.session.commit()

    return jsonify({"message": "Company added successfully"})


@company_bp.route('/companies', methods=['GET'])
def get_companies():
    companies = Company.query.all()

    return jsonify([
        {"id": c.id, "name": c.name}
        for c in companies
    ])
