from sqlalchemy import Column, Integer, String, ForeignKey, Table, Text
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()

# Таблица для связи Many-to-Many: Студенты <-> Курсы
enrollments = Table(
    'enrollments',
    Base.metadata,
    Column('student_id', ForeignKey('users.id'), primary_key=True),
    Column('course_id', ForeignKey('courses.id'), primary_key=True)
)

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)

    # 1:1 связь с Профилем
    profile = relationship("Profile", back_populates="user", uselist=False, cascade="all, delete")
    
    # 1:N связь: Пользователь как создатель курсов
    created_courses = relationship("Course", back_populates="author")
    
    # N:N связь: Пользователь как студент на курсах
    enrolled_courses = relationship("Course", secondary=enrollments, back_populates="students")

class Profile(Base):
    __tablename__ = 'profiles'
    id = Column(Integer, primary_key=True)
    bio = Column(Text)
    github_link = Column(String(100))
    user_id = Column(Integer, ForeignKey('users.id'), unique=True)
    
    user = relationship("User", back_populates="profile")

class Course(Base):
    __tablename__ = 'courses'
    id = Column(Integer, primary_key=True)
    title = Column(String(100), nullable=False)
    description = Column(Text)
    author_id = Column(Integer, ForeignKey('users.id'))

    author = relationship("User", back_populates="created_courses")
    students = relationship("User", secondary=enrollments, back_populates="enrolled_courses")