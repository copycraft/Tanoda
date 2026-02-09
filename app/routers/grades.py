from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas, core
from app.core.db import get_db

router = APIRouter(prefix="/grades", tags=["grades"])


@router.get("/", response_model=list[schemas.Grade])
def list_grades(db: Session = Depends(get_db), user: models.User = Depends(core.get_current_user)):
    return db.query(models.Grade).filter(models.Grade.school_id == user.school_id).all()


@router.post("/", response_model=schemas.Grade)
def create_grade(
    grade: schemas.GradeCreate,
    db: Session = Depends(get_db),
    user: models.User = Depends(core.require_role(["teacher"]))
):
    # Verify teacher teaches this lesson (linked to timetable)
    lesson = db.query(models.Lesson).filter(
        models.Lesson.id == grade.lesson_id,
        models.Lesson.teacher_id == user.id
    ).first()

    if not lesson:
        raise HTTPException(status_code=403, detail="You cannot grade this lesson/student")

    new_grade = models.Grade(
        school_id=user.school_id,
        student_id=grade.student_id,
        teacher_id=user.id,
        value=grade.value,
        weight=grade.weight
    )
    db.add(new_grade)
    db.commit()
    db.refresh(new_grade)
    return new_grade
