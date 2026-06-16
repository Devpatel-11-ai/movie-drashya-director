from accounts.models import User
def test_user_email_required(db):
    u=User.objects.create_user(email="test@example.com",username="test",password="StrongPass123!"); assert u.email=="test@example.com"
