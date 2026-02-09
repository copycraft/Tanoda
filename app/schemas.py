from pydantic import BaseModel, EmailStr
from typing import Optional, List
from uuid import UUID
from datetime import datetime
from app.models import UserRole


# ----------------------
# User Schemas
# ----------------------
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: UserRole


class UserOut(BaseModel):
    id: UUID
    email: EmailStr
    role: UserRole
    active: bool
    created_at: datetime

    class Config:
        orm_mode = True


class UserLogin(BaseModel):
    email: EmailStr
    password: str
    school_code: str  # required for multi-school login


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ----------------------
# School Schemas
# ----------------------
class SchoolCreate(BaseModel):
    name: str
    code: str


class SchoolOut(BaseModel):
    id: UUID
    name: str
    code: str
    active: bool

    class Config:
        orm_mode = True


# ----------------------
# Class Schemas
# ----------------------
class ClassCreate(BaseModel):
    name: str


class ClassOut(BaseModel):
    id: UUID
    name: str

    class Config:
        orm_mode = True


# ----------------------
# Student Schemas
# ----------------------
class StudentCreate(BaseModel):
    user_id: UUID
    class_id: UUID
    birth_date: Optional[datetime]


class StudentOut(BaseModel):
    id: UUID
    user_id: UUID
    class_id: UUID
    birth_date: Optional[datetime]

    class Config:
        orm_mode = True


# ----------------------
# Grade Schemas
# ----------------------
class GradeCreate(BaseModel):
    student_id: UUID
    teacher_id: UUID
    value: int
    weight: Optional[int] = 1


class GradeOut(BaseModel):
    id: UUID
    student_id: UUID
    teacher_id: UUID
    value: int
    weight: int
    created_at: datetime

    class Config:
        orm_mode = True


# ----------------------
# Absence Schemas
# ----------------------
class AbsenceCreate(BaseModel):
    student_id: UUID
    date: datetime
    lesson: int
    reason: Optional[str] = None


class AbsenceOut(BaseModel):
    id: UUID
    student_id: UUID
    date: datetime
    lesson: int
    justified: bool
    reason: Optional[str]
    created_at: datetime

    class Config:
        orm_mode = True
