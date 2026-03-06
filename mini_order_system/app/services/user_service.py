from app.models.user_model import User
from app.utils.id_generator import generate_id

def create_user(db, name, email):
    user = User(
        id=generate_id(),
        name=name,
        email=email
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_users(db):
    return db.query(User).all()