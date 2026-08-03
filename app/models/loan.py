from app import db

class Loan(db.Model):
    __tablename__ = 'loans'
    loan_id = db.Column(db.Integer, primary_key=True)
    borrower_id = db.Column(db.Integer, db.ForeignKey('borrowers.borrower_id'), nullable=False)
    loan_amount = db.Column(db.Numeric(12,2), nullable=False)
    interest_rate = db.Column(db.Numeric(5,2), nullable=False)
    duration_month = db.Column(db.Integer, nullable=False)
    application_date = db.Column(db.Date)
    approval_date = db.Column(db.Date)
    status = db.Column(db.Enum('PENDING', 'APPROVED', 'REJECTED', 'COMPLETED'), default='PENDING')
    approved_by = db.Column(db.Integer, db.ForeignKey('users.user_id'))
    rejection_reason = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())

    schedules = db.relationship('RepaymentSchedule', backref='loans', lazy=True)