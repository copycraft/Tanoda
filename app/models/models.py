import enum
import uuid
from sqlalchemy import Column, String, Boolean, ForeignKey, DateTime, Enum, Integer, Table
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from app.models.base import Base

class UserRole(str, enum.Enum):
    student = "student"
    parent = "parent"
    teacher = "teacher"
    admin = "admin"

class School(Base):
    __tablename__ = "schools"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    code = Column(String, unique=True, nullable=False)
    active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class SchoolConfig(Base):
    __tablename__ = "school_configs"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUID(as_uuid=True), ForeignKey("schools.id"), unique=True)
    grading_scale = Column(String, default="1-5")
    allow_parent_login = Column(Boolean, default=True)
    absence_justification_deadline_days = Column(Integer, default=7)
    timetable_lessons_per_day = Column(Integer, default=6)

class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUID(as_uuid=True), ForeignKey("schools.id"))
    email = Column(String, nullable=False, unique=True)
    password_hash = Column(String, nullable=False)
    role = Column(Enum(UserRole), nullable=False)
    active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Class(Base):
    __tablename__ = "classes"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUID(as_uuid=True), ForeignKey("schools.id"))
    name = Column(String, nullable=False)

class Student(Base):
    __tablename__ = "students"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    class_id = Column(UUID(as_uuid=True), ForeignKey("classes.id"))
    birth_date = Column(DateTime)

class Lesson(Base):
    __tablename__ = "lessons"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUID(as_uuid=True), ForeignKey("schools.id"))
    class_id = Column(UUID(as_uuid=True), ForeignKey("classes.id"))
    teacher_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    subject = Column(String, nullable=False)
    day_of_week = Column(Integer)  # 0=Mon, 6=Sun
    lesson_number = Column(Integer)  # period number

class Grade(Base):
    __tablename__ = "grades"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUID(as_uuid=True), ForeignKey("schools.id"))
    student_id = Column(UUID(as_uuid=True), ForeignKey("students.id"))
    teacher_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    value = Column(Integer, nullable=False)
    weight = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)

class Absence(Base):
    __tablename__ = "absences"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUID(as_uuid=True), ForeignKey("schools.id"))
    student_id = Column(UUID(as_uuid=True), ForeignKey("students.id"))
    date = Column(DateTime, nullable=False)
    lesson = Column(Integer, nullable=False)
    justified = Column(Boolean, default=False)
    reason = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
