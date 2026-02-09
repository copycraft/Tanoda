from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas, core
from app.core.db import get_db

router = APIRouter(prefix="/timetable", tags=["timetable"])


@router.get("/", response_model=list[schemas.Lesson])
def list_lessons(db: Session = Depends(get_db), user: models.User = Depends(core.get_current_user)):
    return db.query(models.Lesson).filter(models.Lesson.school_id == user.school_id).all()


@router.post("/", response_model=schemas.Lesson)
def create_lesson(
    lesson: schemas.LessonCreate,
    db: Session = Depends(get_db),
    user: models.User = Depends(core.require_role(["teacher", "admin"]))
):
    # If teacher, ensure they are creating lessons only for themselves
    if user.role.value == "teacher":
        lesson.teacher_id = user.id

    new_lesson = models.Lesson(
        **lesson.dict(),
        school_id=user.school_id
    )
    db.add(new_lesson)
    db.commit()
    db.refresh(new_lesson)
    return new_lesson
