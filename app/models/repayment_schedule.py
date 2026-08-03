from app import db

class RepaymentSchedule(db.Model):
    __tablename__ = 'repayment_schedule'
    schedule_id = db.Column(db.Integer, primary_key=True)
    loan_id = db.Column(db.Integer, db.ForeignKey('loans.loan_id'), nullable=False)
    installment_no = db.Column(db.Integer, nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    principal = db.Column(db.Numeric(12,2))
    interest = db.Column(db.Numeric(12,2))
    total_payment = db.Column(db.Numeric(12,2))
    balance = db.Column(db.Numeric(12,2))
    status = db.Column(db.Enum('PENDING', 'PAID', 'OVERDUE'), default='PENDING')

    payments = db.relationship('Payment', backref='schedule', lazy=True)