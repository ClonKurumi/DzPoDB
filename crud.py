from sqlalchemy.orm import Session
from models import User, Profile, Course

# Bonus: get_or_create
def get_or_create_user(session: Session, username: str, email: str):
    user = session.query(User).filter_by(username=username).first()
    if not user:
        user = User(username=username, email=email)
        session.add(user)
        session.commit()
    return user

# CRUD для User
def create_user(session: Session, username: str, email: str, bio: str):
    new_user = User(username=username, email=email)
    new_user.profile = Profile(bio=bio)
    session.add(new_user)
    session.commit()
    return new_user

def get_user_by_id(session: Session, user_id: int):
    return session.query(User).get(user_id)

def update_user_email(session: Session, user_id: int, new_email: str):
    user = session.query(User).get(user_id)
    if user:
        user.email = new_email
        session.commit()
    return user

def delete_user(session: Session, user_id: int):
    user = session.query(User).get(user_id)
    if user:
        session.delete(user)
        session.commit()

# Сложные запросы
def get_courses_by_student_email(session: Session, email: str):
    return session.query(Course).join(Course.students).filter(User.email == email).all()