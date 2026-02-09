from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional
from app.models.models import UserRole
from uuid import UUID

class SchoolBase(BaseModel):
    name: str
    code: str

class SchoolCreate(SchoolBase):
    pass

class School(SchoolBase):
    id: UUID
    active: bool
    created_at: datetime

    class Config:
        from_attributes = True

class UserBase(BaseModel):
    email: EmailStr
    role: UserRole

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: UUID
    active: bool
    created_at: datetime
    school_id: UUID

    class Config:
        from_attributes = True

class ClassBase(BaseModel):
    name: str

class ClassCreate(ClassBase):
    pass

class Class(ClassBase):
    id: UUID
    school_id: UUID

    class Config:
        from_attributes = True

class StudentBase(BaseModel):
    class_id: UUID
    birth_date: datetime

class StudentCreate(StudentBase):
    user_id: UUID

class Student(StudentBase):
    id: UUID
    user_id: UUID

    class Config:
        from_attributes = True

class LessonBase(BaseModel):
    class_id: UUID
    subject: str
    day_of_week: int
    lesson_number: int

class LessonCreate(LessonBase):
    teacher_id: Optional[UUID]

class Lesson(LessonBase):
    id: UUID
    school_id: UUID
    teacher_id: UUID

    class Config:
        from_attributes = True

class GradeBase(BaseModel):
    student_id: UUID
    value: int
    weight: Optional[int] = 1
    lesson_id: UUID

class GradeCreate(GradeBase):
    pass

class Grade(GradeBase):
    id: UUID
    school_id: UUID
    teacher_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True

class AbsenceBase(BaseModel):
    student_id: UUID
    date: datetime
    lesson: int
    justified: Optional[bool] = False
    reason: Optional[str]

class AbsenceCreate(AbsenceBase):
    pass

class Absence(AbsenceBase):
    id: UUID
    school_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
