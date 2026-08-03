from app import db

class Borrower(db.Model):
    __tablename__ = 'borrowers'
    borrower_id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    gender = db.Column(db.Enum('Male', 'Female'), nullable=False)
    date_of_birth = db.Column(db.Date,nullable=False)
    phone = db.Column(db.String(20),nullable=False, unique=True)
    email = db.Column(db.String(100),nullable=False, unique=True)
    address = db.Column(db.Text,nullable=False)
    national_id = db.Column(db.String(30), unique=True)
    occupation = db.Column(db.String(100),nullable=False)
    monthly_income = db.Column(db.Numeric(12,2),nullable=False)
    status = db.Column(db.Enum('ACTIVE', 'INACTIVE'), default='ACTIVE')
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())

    loans = db.relationship('Loan', backref='borrower', lazy=True)