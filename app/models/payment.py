from app import db

class Payment(db.Model):
    __tablename__ = 'payments'
    payment_id = db.Column(db.Integer, primary_key=True)
    schedule_id = db.Column(db.Integer, db.ForeignKey('repayment_schedule.schedule_id'), nullable=False)
    payment_date = db.Column(db.Date)
    amount_paid = db.Column(db.Numeric(12,2))
    reference_no = db.Column(db.String(100), nullable=True)
    payment_method = db.Column(db.Enum('Cash', 'Bank', 'ABA', 'ACLEDA'))
    received_by = db.Column(db.Integer, db.ForeignKey('users.user_id'))
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())