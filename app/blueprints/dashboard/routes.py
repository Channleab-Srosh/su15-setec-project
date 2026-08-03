# from flask import render_template
# from flask_login import login_required
# from app import db
# from app.models import Borrower, Loan, RepaymentSchedule, Payment
# from datetime import datetime
# from . import dashboard_bp
#
# @dashboard_bp.route('/')
# @login_required
# def index():
#     total_borrowers = Borrower.query.count()
#     pending_loans = Loan.query.filter_by(status='PENDING').count()
#     approved_loans = Loan.query.filter_by(status='APPROVED').count()
#     rejected_loans = Loan.query.filter_by(status='REJECTED').count()
#     completed_loans = Loan.query.filter_by(status='COMPLETED').count()
#     active_loans = Loan.query.filter(Loan.status.in_(['APPROVED', 'PENDING'])).count()
#     total_disbursed = db.session.query(db.func.sum(Loan.loan_amount)).filter(Loan.status == 'APPROVED').scalar() or 0
#     today = datetime.now().date()
#     overdue_count = RepaymentSchedule.query.filter(RepaymentSchedule.due_date < today, RepaymentSchedule.status == 'PENDING').count()
#     now = datetime.now()
#     monthly_collection = db.session.query(db.func.sum(Payment.amount_paid)).filter(
#         db.extract('month', Payment.payment_date) == now.month,
#         db.extract('year', Payment.payment_date) == now.year
#     ).scalar() or 0
#     recent_borrowers = Borrower.query.order_by(Borrower.created_at.desc()).limit(5).all()
#
#     return render_template(
#         'dashboard.html',
#         total_borrowers=total_borrowers,
#         pending_loans=pending_loans,
#         approved_loans=approved_loans,
#         rejected_loans=rejected_loans,
#         completed_loans=completed_loans,
#         active_loans=active_loans,
#         total_disbursed=total_disbursed,
#         overdue_count=overdue_count,
#         monthly_collection=monthly_collection,
#         recent_borrowers=recent_borrowers
#     )

#
# from flask import render_template
# from flask_login import login_required
# from app import db
# from app.models import Borrower, Loan, RepaymentSchedule, Payment
# from datetime import datetime, timedelta
# import json
# from . import dashboard_bp
#
# @dashboard_bp.route('/')
# @login_required
# def index():
#     # --- Basic stats ---
#     total_borrowers = Borrower.query.count()
#     pending_loans = Loan.query.filter_by(status='PENDING').count()
#     approved_loans = Loan.query.filter_by(status='APPROVED').count()
#     rejected_loans = Loan.query.filter_by(status='REJECTED').count()
#     completed_loans = Loan.query.filter_by(status='COMPLETED').count()
#
#     active_loans = Loan.query.filter(Loan.status.in_(['APPROVED', 'PENDING'])).count()
#     total_disbursed = db.session.query(db.func.sum(Loan.loan_amount)).filter(Loan.status == 'APPROVED').scalar() or 0
#     today = datetime.now().date()
#     overdue_count = RepaymentSchedule.query.filter(
#         RepaymentSchedule.due_date < today,
#         RepaymentSchedule.status == 'PENDING'
#     ).count()
#     now = datetime.now()
#     monthly_collection = db.session.query(db.func.sum(Payment.amount_paid)).filter(
#         db.extract('month', Payment.payment_date) == now.month,
#         db.extract('year', Payment.payment_date) == now.year
#     ).scalar() or 0
#     recent_borrowers = Borrower.query.order_by(Borrower.created_at.desc()).limit(5).all()
#
#     # --- Chart data: Monthly loan applications & disbursements (last 12 months) ---
#     month_labels = []
#     applications_data = []
#     disbursements_data = []
#     payments_data = []
#
#     for i in range(11, -1, -1):
#         month_date = now.replace(day=1) - timedelta(days=30*i)
#         month_start = month_date.replace(day=1)
#         if month_date.month == 12:
#             next_month = month_date.replace(year=month_date.year+1, month=1, day=1)
#         else:
#             next_month = month_date.replace(month=month_date.month+1, day=1)
#         month_labels.append(month_date.strftime('%b %Y'))
#
#         # Applications count in that month
#         apps = Loan.query.filter(
#             Loan.application_date >= month_start,
#             Loan.application_date < next_month
#         ).count()
#         applications_data.append(apps)
#
#         # Disbursed amount (approved loans) in that month
#         disbursed = db.session.query(db.func.sum(Loan.loan_amount)).filter(
#             Loan.approval_date >= month_start,
#             Loan.approval_date < next_month,
#             Loan.status == 'APPROVED'
#         ).scalar() or 0
#         disbursements_data.append(float(disbursed))
#
#         # Payments collected in that month
#         paid = db.session.query(db.func.sum(Payment.amount_paid)).filter(
#             Payment.payment_date >= month_start,
#             Payment.payment_date < next_month
#         ).scalar() or 0
#         payments_data.append(float(paid))
#
#     # --- Chart data: Loan status distribution ---
#     status_counts = {
#         'PENDING': pending_loans,
#         'APPROVED': approved_loans,
#         'REJECTED': rejected_loans,
#         'COMPLETED': completed_loans
#     }
#
#     # Pass as JSON strings for Chart.js
#     return render_template(
#         'dashboard.html',
#         total_borrowers=total_borrowers,
#         pending_loans=pending_loans,
#         approved_loans=approved_loans,
#         rejected_loans=rejected_loans,
#         completed_loans=completed_loans,
#         active_loans=active_loans,
#         total_disbursed=total_disbursed,
#         overdue_count=overdue_count,
#         monthly_collection=monthly_collection,
#         recent_borrowers=recent_borrowers,
#         month_labels=json.dumps(month_labels),
#         applications_data=json.dumps(applications_data),
#         disbursements_data=json.dumps(disbursements_data),
#         payments_data=json.dumps(payments_data),
#         status_labels=json.dumps(list(status_counts.keys())),
#         status_data=json.dumps(list(status_counts.values()))
#     )


from flask import render_template
from flask_login import login_required
from app import db
from app.models import Borrower, Loan, RepaymentSchedule, Payment
from datetime import datetime
import json
from . import dashboard_bp


def _add_months(source_date, months):
    """Return the first of the month `months` away from source_date.
    Avoids the drift/duplicate-month bug you get from timedelta(days=30*i),
    since not every month is 30 days.
    """
    month_index = source_date.month - 1 + months
    year = source_date.year + month_index // 12
    month = month_index % 12 + 1
    return source_date.replace(year=year, month=month, day=1)


@dashboard_bp.route('/')
@login_required
def index():
    # --- Basic stats ---
    total_borrowers = Borrower.query.count()
    pending_loans = Loan.query.filter_by(status='PENDING').count()
    approved_loans = Loan.query.filter_by(status='APPROVED').count()
    rejected_loans = Loan.query.filter_by(status='REJECTED').count()
    completed_loans = Loan.query.filter_by(status='COMPLETED').count()

    active_loans = Loan.query.filter(Loan.status.in_(['APPROVED', 'PENDING'])).count()
    total_disbursed = db.session.query(db.func.sum(Loan.loan_amount)).filter(Loan.status == 'APPROVED').scalar() or 0
    today = datetime.now().date()
    overdue_count = RepaymentSchedule.query.filter(
        RepaymentSchedule.due_date < today,
        RepaymentSchedule.status == 'PENDING'
    ).count()
    now = datetime.now()
    monthly_collection = db.session.query(db.func.sum(Payment.amount_paid)).filter(
        db.extract('month', Payment.payment_date) == now.month,
        db.extract('year', Payment.payment_date) == now.year
    ).scalar() or 0
    recent_borrowers = Borrower.query.order_by(Borrower.created_at.desc()).limit(5).all()

    # --- Chart data: Monthly loan applications & disbursements (last 12 months) ---
    month_labels = []
    applications_data = []
    disbursements_data = []
    payments_data = []

    this_month_start = now.replace(day=1)

    for i in range(11, -1, -1):
        month_start = _add_months(this_month_start, -i)
        next_month = _add_months(month_start, 1)
        month_labels.append(month_start.strftime('%b %Y'))

        # Applications count in that month
        apps = Loan.query.filter(
            Loan.application_date >= month_start,
            Loan.application_date < next_month
        ).count()
        applications_data.append(apps)

        # Disbursed amount (approved loans) in that month
        disbursed = db.session.query(db.func.sum(Loan.loan_amount)).filter(
            Loan.approval_date >= month_start,
            Loan.approval_date < next_month,
            Loan.status == 'APPROVED'
        ).scalar() or 0
        disbursements_data.append(float(disbursed))

        # Payments collected in that month
        paid = db.session.query(db.func.sum(Payment.amount_paid)).filter(
            Payment.payment_date >= month_start,
            Payment.payment_date < next_month
        ).scalar() or 0
        payments_data.append(float(paid))

    # --- Chart data: Loan status distribution ---
    status_counts = {
        'PENDING': pending_loans,
        'APPROVED': approved_loans,
        'REJECTED': rejected_loans,
        'COMPLETED': completed_loans
    }

    return render_template(
        'dashboard.html',
        total_borrowers=total_borrowers,
        pending_loans=pending_loans,
        approved_loans=approved_loans,
        rejected_loans=rejected_loans,
        completed_loans=completed_loans,
        active_loans=active_loans,
        total_disbursed=total_disbursed,
        overdue_count=overdue_count,
        monthly_collection=monthly_collection,
        recent_borrowers=recent_borrowers,
        month_labels=json.dumps(month_labels),
        applications_data=json.dumps(applications_data),
        disbursements_data=json.dumps(disbursements_data),
        payments_data=json.dumps(payments_data),
        status_labels=json.dumps(list(status_counts.keys())),
        status_data=json.dumps(list(status_counts.values()))
    )
