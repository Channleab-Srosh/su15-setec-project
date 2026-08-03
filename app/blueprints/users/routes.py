import random
import string

from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models import User
from . import users_bp

@users_bp.route('/')
@login_required
def index():
    if not current_user.is_admin:
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard.index'))
    users = User.query.all()
    return render_template('users/index.html', users=users)

@users_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if not current_user.is_admin:
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard.index'))
    if request.method == 'POST':
        username = request.form['username']
        email = request.form.get('email')

        # Check if email already exists
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash('Email already registered. Please use a different email.', 'danger')
            return render_template('users/form.html', user=None)
        # Check if username already exists
        if User.query.filter_by(username=username).first():
            flash('Username already taken. Please choose a different one.', 'danger')
            return render_template('users/form.html', user=None)

        # Check if email already exists
        if User.query.filter_by(email=email).first():
            flash('Email already registered. Please use a different email.', 'danger')
            return render_template('users/form.html', user=None)

        # Generate random 10‑character password
        chars = string.ascii_letters + string.digits + "!@#$%^&*"
        temp_password = ''.join(random.choices(chars, k=10))

        user = User(
            full_name=request.form['full_name'],
            username=request.form['username'],
            email=request.form.get('email'),
            role=request.form['role'],
            status='ACTIVE',
            must_change_password = 1 if request.form.get('must_change_password') else 0
        )
        user.set_password(temp_password)
        # user.set_password(request.form['password'])
        db.session.add(user)
        db.session.commit()
        flash(f'User created successfully. Temporary password: {temp_password} (user must change on first login)',
              'success')
        # flash('User created successfully.', 'success')
        return redirect(url_for('users.index'))

    return render_template('users/form.html', user=None)

@users_bp.route('/reset/<int:id>', methods=['POST'])
@login_required
def reset_password(id):
    if not current_user.is_admin:
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard.index'))
    user = User.query.get_or_404(id)
    import random, string
    temp_password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    user.set_password(temp_password)
    user.must_change_password = 1
    db.session.commit()
    flash(f'Password reset to: {temp_password} (user must change on next login)', 'info')
    return redirect(url_for('users.index'))

@users_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    if not current_user.is_admin:
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard.index'))
    user = User.query.get_or_404(id)
    if request.method == 'POST':
        email = request.form.get('email')

        # Check if email already exists for a different user
        existing_user = User.query.filter_by(email=email).first()
        if existing_user and existing_user.user_id != id:
            flash('Email already registered to another user. Please use a different email.', 'danger')
            return render_template('users/form.html', user=user)

        user.full_name = request.form['full_name']
        user.username = request.form['username']
        user.role = request.form['role']
        user.status = request.form['status']
        if request.form.get('password'):
            user.set_password(request.form['password'])
        db.session.commit()
        flash('User updated.', 'success')
        return redirect(url_for('users.index'))
    return render_template('users/form.html', user=user)

@users_bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    if not current_user.is_admin:
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard.index'))
    user = User.query.get_or_404(id)
    if user.user_id == current_user.user_id:
        flash('Cannot delete yourself.', 'danger')
        return redirect(url_for('users.index'))
    db.session.delete(user)
    db.session.commit()
    flash('User deleted.', 'success')
    return redirect(url_for('users.index'))