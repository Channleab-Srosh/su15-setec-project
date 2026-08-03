from app import create_app, db
from app.models import User

app = create_app()
with app.app_context():
    # Delete existing admin if any (to avoid duplicate)
    User.query.filter_by(username='admin').delete()
    admin = User(
        full_name='Administrator',
        username='admin',
        role='ADMIN',
        status='ACTIVE'
    )
    admin.set_password('admin123')
    db.session.add(admin)
    db.session.commit()
    print("✅ Admin user created: admin / admin123")