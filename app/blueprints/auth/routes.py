from flask import render_template, redirect, url_for, flash, request, session
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import User
from . import auth_bp
from ...utils import is_strong_password


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    session.pop('_flashes', None)
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = User.query.filter_by(username=username).first()
        if not user:
            flash('Invalid username or password', 'danger')
        elif user.status == 'INACTIVE':
            flash('Your account is inactive. Please contact administrator.', 'danger')
        elif user.check_password(password):
        # if user and user.check_password(password) and user.status == 'ACTIVE':
            login_user(user)
            # Set session as permanent (so timeout applies)
            session.permanent = True
            if user.must_change_password:
                return redirect(url_for('auth.change_password'))
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('dashboard.index'))
        else:
            flash('Invalid username or password', 'danger')
    return render_template('auth/login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    session.pop('_flashes', None)
    logout_user()
    flash('Logged out.', 'info')
    return redirect(url_for('auth.login'))
@auth_bp.route('/change-password', methods=['GET', 'POST'])
@login_required
def change_password():
    if not current_user.must_change_password:
        return redirect(url_for('dashboard.index'))
    if request.method == 'POST':
        new_password = request.form.get('password')
        confirm = request.form.get('confirm_password')
        if new_password != confirm:
            flash('Passwords do not match.', 'danger')
            return render_template('auth/change_password.html')

        # Validate password strength
        valid, msg = is_strong_password(new_password)
        if not valid:
            flash(msg, 'danger')
            return render_template('auth/change_password.html')

        current_user.set_password(new_password)
        current_user.must_change_password = False
        db.session.commit()
        flash('Password changed successfully.', 'success')
        return redirect(url_for('dashboard.index'))
    return render_template('auth/change_password.html')


@auth_bp.route('/db-test')
def db_test():
    from app import db
    try:
        db.session.execute("SELECT 1")
        return "Database connected"
    except Exception as e:
        return f"Database error: {e}"