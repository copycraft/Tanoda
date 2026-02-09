from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas, core
from app.core.db import get_db

router = APIRouter(prefix="/students", tags=["students"])


@router.get("/", response_model=list[schemas.Student])
def list_students(db: Session = Depends(get_db), user: models.User = Depends(core.get_current_user)):
    return (
        db.query(models.Student)
        .join(models.Class)
        .filter(models.Class.school_id == user.school_id)
        .all()
    )


@router.post("/", response_model=schemas.Student)
def create_student(
    student: schemas.StudentCreate,
    db: Session = Depends(get_db),
    _: models.User = Depends(core.require_role(["admin", "teacher"]))
):
    new_student = models.Student(**student.dict())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student
