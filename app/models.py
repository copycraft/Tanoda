import uuid
from datetime import datetime
from sqlalchemy import Column, String, Boolean, Enum, ForeignKey, Integer, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.db import Base
import enum


# ----------------------
# User Roles
# ----------------------
class UserRole(enum.Enum):
    student = "student"
    parent = "parent"
    teacher = "teacher"
    admin = "admin"


# ----------------------
# Schools
# ----------------------
class School(Base):
    __tablename__ = "schools"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    code = Column(String, unique=True, nullable=False)  # short identifier
    active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    users = relationship("User", back_populates="school")
    config = relationship("SchoolConfig", back_populates="school", uselist=False)
    classes = relationship("Class", back_populates="school")


# ----------------------
# School Config
# ----------------------
class SchoolConfig(Base):
    __tablename__ = "school_configs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUID(as_uuid=True), ForeignKey("schools.id"), unique=True)
    grading_scale = Column(String, default="1-5")
    allow_parent_login = Column(Boolean, default=True)
    absence_justification_deadline_days = Column(Integer, default=7)
    timetable_lessons_per_day = Column(Integer, default=8)

    school = relationship("School", back_populates="config")


# ----------------------
# Users
# ----------------------
class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUID(as_uuid=True), ForeignKey("schools.id"), nullable=False)
    email = Column(String, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
    role = Column(Enum(UserRole), nullable=False)
    active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    school = relationship("School", back_populates="users")
    student_profile = relationship("Student", back_populates="user", uselist=False)


# ----------------------
# Classes
# ----------------------
class Class(Base):
    __tablename__ = "classes"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUID(as_uuid=True), ForeignKey("schools.id"))
    name = Column(String, nullable=False)

    school = relationship("School", back_populates="classes")
    students = relationship("Student", back_populates="class_")


# ----------------------
# Students
# ----------------------
class Student(Base):
    __tablename__ = "students"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    class_id = Column(UUID(as_uuid=True), ForeignKey("classes.id"))
    birth_date = Column(DateTime, nullable=True)

    user = relationship("User", back_populates="student_profile")
    class_ = relationship("Class", back_populates="students")
    grades = relationship("Grade", back_populates="student")
    absences = relationship("Absence", back_populates="student")


# ----------------------
# Grades
# ----------------------
class Grade(Base):
    __tablename__ = "grades"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUID(as_uuid=True), ForeignKey("schools.id"))
    student_id = Column(UUID(as_uuid=True), ForeignKey("students.id"))
    teacher_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    value = Column(Integer, nullable=False)
    weight = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)

    student = relationship("Student", back_populates="grades")


# ----------------------
# Absences
# ----------------------
class Absence(Base):
    __tablename__ = "absences"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUID(as_uuid=True), ForeignKey("schools.id"))
    student_id = Column(UUID(as_uuid=True), ForeignKey("students.id"))
    date = Column(DateTime, nullable=False)
    lesson = Column(Integer, nullable=False)
    justified = Column(Boolean, default=False)
    reason = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    student = relationship("Student", back_populates="absences")
