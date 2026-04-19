from database import init_db, SessionLocal
from crud import *
from models import Course

def run_demo():
    init_db()
    db = SessionLocal()

    # 1. Создание данных (Create)
    u1 = create_user(db, "daud_dev", "daud@example.com", "Python & Java Developer")
    u2 = create_user(db, "anna_observer", "anna@night.com", "Visual Novel Enthusiast")
    
    # 2. Создание курсов (1:N)
    c1 = Course(title="Java Patterns", description="Deep dive into OOP", author=u1)
    c2 = Course(title="Game Design 101", description="Creating levels in GD", author=u1)
    db.add_all([c1, c2])
    db.commit()

    # 3. Подписка на курсы (N:N)
    u2.enrolled_courses.append(c1)
    db.commit()

    # 4. Поиск (Read)
    user = get_user_by_id(db, 1)
    print(f"Найден пользователь: {user.username}, Bio: {user.profile.bio}")

    # 5. Обновление (Update)
    update_user_email(db, 1, "new_daud@tuf.com")

    # 6. Запрос через связи
    courses = get_courses_by_student_email(db, "anna@night.com")
    print(f"Курсы, на которые записана Анна: {[c.title for c in courses]}")

    db.close()

if __name__ == "__main__":
    run_demo()