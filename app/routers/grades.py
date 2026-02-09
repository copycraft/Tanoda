from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app import schemas, models
from app.deps import get_current_user, require_role

router = APIRouter(prefix="/grades", tags=["grades"])


@router.post("/", response_model=schemas.GradeOut, dependencies=[Depends(require_role(["teacher"]))])
def add_grade(grade: schemas.GradeCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    db_grade = models.Grade(
        student_id=grade.student_id,
        teacher_id=current_user.id,
        value=grade.value,
        weight=grade.weight,
        school_id=current_user.school_id
    )
    db.add(db_grade)
    db.commit()
    db.refresh(db_grade)
    return db_grade


@router.get("/", response_model=list[schemas.GradeOut], dependencies=[Depends(require_role(["teacher", "admin", "parent", "student"]))])
def list_grades(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return db.query(models.Grade).filter(models.Grade.school_id == current_user.school_id).all()
