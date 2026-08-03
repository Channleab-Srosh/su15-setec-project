import re
# from sqlite3 import IntegrityError
from sqlalchemy.exc import IntegrityError

from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required
from app import db
from app.models import Borrower
from . import borrowers_bp

@borrowers_bp.route('/')
@login_required
def index():
    borrowers = Borrower.query.all()
    return render_template('borrowers/index.html', borrowers=borrowers)

def validate_email(email):
    return re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email) is not None

def validate_phone(phone):
    cleaned = re.sub(r'[^\d+]', '', phone)
    return len(cleaned) >= 7


@borrowers_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        # Get data
        full_name = request.form.get('full_name', '').strip()
        gender = request.form.get('gender', '').strip()
        date_of_birth = request.form.get('date_of_birth', '').strip() or None
        phone = request.form.get('phone', '').strip()
        email = request.form.get('email', '').strip()
        address = request.form.get('address', '').strip()
        national_id = request.form.get('national_id', '').strip()
        occupation = request.form.get('occupation', '').strip()
        monthly_income = request.form.get('monthly_income', '').strip()

        # Validation
        errors = {}
        if not full_name:
            errors['full_name'] = 'Full name is required.'
        if not gender:
            errors['gender'] = 'Gender is required.'
        if not phone:
            errors['phone'] = 'Phone number is required.'
        elif not validate_phone(phone):
            errors['phone'] = 'Phone number must have at least 7 digits.'
        if not email:
            errors['email'] = 'Email is required.'
        elif not validate_email(email):
            errors['email'] = 'Please enter a valid email address.'
        if not address:
            errors['address'] = 'Address is required.'
        if not national_id:
            errors['national_id'] = 'National ID is required.'
        if not occupation:
            errors['occupation'] = 'Occupation is required.'
        if not monthly_income:
            errors['monthly_income'] = 'Monthly income is required.'
        else:
            try:
                float(monthly_income)
            except ValueError:
                errors['monthly_income'] = 'Monthly income must be a number.'
                # --- Check for existing email or phone ---
            if Borrower.query.filter_by(email=email).first():
                errors['email'] = 'Email already exists.'
            if Borrower.query.filter_by(phone=phone).first():
                errors['phone'] = 'Phone already exists.'

        if errors:
            for field, msg in errors.items():
                flash(f'{field.replace("_", " ").title()}: {msg}', 'error')
            return render_template('borrowers/form.html', borrower=None, form_data=request.form)
        #
        # borrower = Borrower(
        #     full_name=request.form['full_name'],
        #     gender=request.form['gender'],
        #     date_of_birth=request.form.get('date_of_birth') or None,
        #     phone=request.form['phone'],
        #     email=request.form['email'],
        #     address=request.form['address'],
        #     national_id=request.form['national_id'],
        #     occupation=request.form['occupation'],
        #     monthly_income=request.form['monthly_income']
        # )
            # Create borrower
        borrower = Borrower(
            full_name=full_name,
            gender=gender,
            date_of_birth=date_of_birth,
            phone=phone,
            email=email,
            address=address,
            national_id=national_id,
            occupation=occupation,
            monthly_income=monthly_income
        )
        try:
            db.session.add(borrower)
            db.session.commit()
            flash('Borrower created.', 'success')
            return redirect(url_for('borrowers.index'))
        except IntegrityError:
            db.session.rollback()
            flash('A borrower with that email, phone, or national ID already exists.', 'error')
            return render_template('borrowers/form.html', borrower=None, form_data=request.form)
    return render_template('borrowers/form.html', borrower=None)

# @borrowers_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
# @login_required
# def edit(id):
#     borrower = Borrower.query.get_or_404(id)
#     if request.method == 'POST':
#         borrower.full_name = request.form['full_name']
#         borrower.gender = request.form['gender']
#         borrower.date_of_birth = request.form.get('date_of_birth') or None
#         borrower.phone = request.form['phone']
#         borrower.email = request.form['email']
#         borrower.address = request.form['address']
#         borrower.national_id = request.form['national_id']
#         borrower.occupation = request.form['occupation']
#         borrower.monthly_income = request.form['monthly_income']
#         db.session.commit()
#         flash('Borrower updated.', 'success')
#         return redirect(url_for('borrowers.index'))
#     return render_template('borrowers/form.html', borrower=borrower)
@borrowers_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    borrower = Borrower.query.get_or_404(id)
    if request.method == 'POST':
        # Get data
        full_name = request.form.get('full_name', '').strip()
        gender = request.form.get('gender', '').strip()
        date_of_birth = request.form.get('date_of_birth', '').strip() or None
        phone = request.form.get('phone', '').strip()
        email = request.form.get('email', '').strip()
        address = request.form.get('address', '').strip()
        national_id = request.form.get('national_id', '').strip()
        occupation = request.form.get('occupation', '').strip()
        monthly_income = request.form.get('monthly_income', '').strip()

        # --- Validate all fields (same as create) ---
        errors = {}
        if not full_name:
            errors['full_name'] = 'Full name is required.'
        if not gender:
            errors['gender'] = 'Gender is required.'
        if not phone:
            errors['phone'] = 'Phone number is required.'
        elif not validate_phone(phone):
            errors['phone'] = 'Phone number must have at least 7 digits.'
        if not email:
            errors['email'] = 'Email is required.'
        elif not validate_email(email):
            errors['email'] = 'Please enter a valid email address.'
        if not address:
            errors['address'] = 'Address is required.'
        if not national_id:
            errors['national_id'] = 'National ID is required.'
        if not occupation:
            errors['occupation'] = 'Occupation is required.'
        if not monthly_income:
            errors['monthly_income'] = 'Monthly income is required.'
        else:
            try:
                float(monthly_income)
            except ValueError:
                errors['monthly_income'] = 'Monthly income must be a number.'

        if errors:
            for field, msg in errors.items():
                flash(f'{field.replace("_", " ").title()}: {msg}', 'error')
            return render_template('borrowers/form.html', borrower=borrower, form_data=request.form)

        # --- Update borrower ---
        borrower.full_name = full_name
        borrower.gender = gender
        borrower.date_of_birth = date_of_birth
        borrower.phone = phone
        borrower.email = email
        borrower.address = address
        borrower.national_id = national_id
        borrower.occupation = occupation
        borrower.monthly_income = monthly_income

        # --- Catch duplicates ---
        try:
            db.session.commit()
            flash('Borrower updated successfully.', 'success')
            return redirect(url_for('borrowers.index'))
        except IntegrityError:
            db.session.rollback()
            return render_template('borrowers/form.html', borrower=borrower, form_data=request.form)
            flash('A borrower with that email, phone already exists.', 'error')

    return render_template('borrowers/form.html', borrower=borrower)

@borrowers_bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    borrower = Borrower.query.get_or_404(id)
    db.session.delete(borrower)
    db.session.commit()
    flash('Borrower deleted.', 'success')
    return redirect(url_for('borrowers.index'))