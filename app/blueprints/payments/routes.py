# from flask import render_template, redirect, url_for, flash, request
# from flask_login import login_required, current_user
# from app import db
# from app.models import RepaymentSchedule, Payment, Loan
# from datetime import datetime
# from . import payments_bp
#
# @payments_bp.route('/record/<int:schedule_id>', methods=['GET', 'POST'])
# @login_required
# def record(schedule_id):
#     schedule = RepaymentSchedule.query.get_or_404(schedule_id)
#     if request.method == 'POST':
#         amount = request.form.get('amount_paid')
#         method = request.form.get('payment_method')
#         if not amount or not method:
#             flash('Amount and method are required.', 'danger')
#             return render_template('payments/record.html', schedule=schedule)
#         payment = Payment(
#             schedule_id=schedule.schedule_id,
#             payment_date=datetime.now().date(),
#             amount_paid=amount,
#             payment_method=method,
#             received_by=current_user.user_id
#         )
#         db.session.add(payment)
#         schedule.status = 'PAID'
#         db.session.commit()
#         loan = schedule.loan
#         if all(s.status == 'PAID' for s in loan.schedules):
#             loan.status = 'COMPLETED'
#             db.session.commit()
#         flash('Payment recorded.', 'success')
#         return redirect(url_for('loans.index'))
#     return render_template('payments/record.html', schedule=schedule)
#
# @payments_bp.route('/history')
# @login_required
# def history():
#     payments = Payment.query.order_by(Payment.payment_date.desc()).all()
#     return render_template('payments/history.html', payments=payments)

from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models import RepaymentSchedule, Payment, Loan, User
from datetime import datetime
from . import payments_bp

# @payments_bp.route('/record/<int:schedule_id>', methods=['GET', 'POST'])
# @login_required
# def record(schedule_id):
#     schedule = RepaymentSchedule.query.get_or_404(schedule_id)
#     if request.method == 'POST':
#         amount = request.form.get('amount_paid')
#         method = request.form.get('payment_method')
#         if not amount or not method:
#             flash('Amount and method are required.', 'danger')
#             return render_template('payments/record.html', schedule=schedule)
#         payment = Payment(
#             schedule_id=schedule.schedule_id,
#             payment_date=datetime.now().date(),
#             amount_paid=amount,
#             payment_method=method,
#             received_by=current_user.user_id,
#             reference_no=request.form.get('reference_no') or None
#         )
#         db.session.add(payment)
#         schedule.status = 'PAID'
#         db.session.commit()
#         loan = schedule.loan
#         if all(s.status == 'PAID' for s in loan.schedules):
#             loan.status = 'COMPLETED'
#             db.session.commit()
#         flash('Payment recorded.', 'success')
#         return redirect(url_for('loans.index'))
#     return render_template('payments/record.html', schedule=schedule)

@payments_bp.route('/history')
@login_required
def history():
    payments = Payment.query.order_by(Payment.payment_date.desc()).all()
    user_lookup = {u.user_id: u.username for u in User.query.all()}  # <-- CHANGED (added)
    return render_template('payments/history.html', payments=payments, user_lookup=user_lookup)  # <-- CHANGED (added user_lookup)

@payments_bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    payment = Payment.query.get_or_404(id)
    schedule = payment.schedule

    db.session.delete(payment)

    # Deleting the payment means that schedule is no longer paid.
    if schedule:
        schedule.status = 'PENDING'
        loan = Loan.query.get(schedule.loan_id)  # <-- CHANGED (was: schedule.loan)
        if loan and loan.status == 'COMPLETED':
            loan.status = 'APPROVED'

    db.session.commit()
    flash('Payment deleted.', 'success')
    return redirect(url_for('payments.history'))

# @payments_bp.route('/delete/<int:id>', methods=['POST'])
# @login_required
# def delete(id):
#     payment = Payment.query.get_or_404(id)
#     schedule = payment.schedule
#
#     db.session.delete(payment)
#
#     # Deleting the payment means that schedule is no longer paid.
#     if schedule:
#         schedule.status = 'PENDING'
#         loan = schedule.loan
#         if loan and loan.status == 'COMPLETED':
#             loan.status = 'APPROVED'
#
#     db.session.commit()
#     flash('Payment deleted.', 'success')
#     return redirect(url_for('payments.history'))


# Add this route to blueprints/payments/routes.py
# Nothing else in the file needs to change — this is a new, additional route.
# Place it anywhere after the imports (e.g. right after the `record` route).
# RepaymentSchedule has no `.loan` relationship, so we resolve the Loan/Borrower
# manually here instead of relying on template-side attribute access.

@payments_bp.route('/select')
@login_required
def select():
    """List all outstanding (unpaid) installments so staff can pick one to record a payment for."""
    raw_schedules = RepaymentSchedule.query.filter(
        RepaymentSchedule.status.in_(['PENDING', 'OVERDUE'])
    ).order_by(RepaymentSchedule.due_date.asc()).all()

    schedules = []
    for s in raw_schedules:
        loan = Loan.query.get(s.loan_id)
        schedules.append({
            'schedule_id': s.schedule_id,
            'loan_id': s.loan_id,
            'installment_no': s.installment_no,
            'due_date': s.due_date,
            'total_payment': s.total_payment,
            'status': s.status,
            'borrower_name': loan.borrower.full_name if loan and loan.borrower else 'Unknown'
        })

    return render_template('payments/select.html', schedules=schedules)

@payments_bp.route('/record/<int:schedule_id>', methods=['GET', 'POST'])
@login_required
def record(schedule_id):
    schedule = RepaymentSchedule.query.get_or_404(schedule_id)
    loan = Loan.query.get_or_404(
        schedule.loan_id)  # <-- CHANGED (moved up, resolved via loan_id instead of schedule.loan)
    borrower_name = loan.borrower.full_name  # <-- CHANGED (added)

    if request.method == 'POST':
        amount = request.form.get('amount_paid')
        method = request.form.get('payment_method')
        reference_no = request.form.get('reference_no') or None  # <-- CHANGED (added, from earlier request)
        if not amount or not method:
            flash('Amount and method are required.', 'danger')
            return render_template('payments/record.html', schedule=schedule,
                                   borrower_name=borrower_name)  # <-- CHANGED (added borrower_name)
        payment = Payment(
            schedule_id=schedule.schedule_id,
            payment_date=datetime.now().date(),
            amount_paid=amount,
            payment_method=method,
            received_by=current_user.user_id,
            reference_no=reference_no  # <-- CHANGED (added, from earlier request)
        )
        db.session.add(payment)
        schedule.status = 'PAID'
        db.session.commit()
        if all(s.status == 'PAID' for s in loan.schedules):  # unchanged logic, just reuses `loan` resolved above
            loan.status = 'COMPLETED'
            db.session.commit()
        flash('Payment recorded.', 'success')
        return redirect(url_for('loans.index'))
    return render_template('payments/record.html', schedule=schedule,
                           borrower_name=borrower_name)  # <-- CHANGED (added borrower_name)
