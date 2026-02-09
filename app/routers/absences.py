from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app import schemas, models
from app.deps import get_current_user, require_role

router = APIRouter(prefix="/absences", tags=["absences"])


@router.post("/", response_model=schemas.AbsenceOut, dependencies=[Depends(require_role(["teacher"]))])
def add_absence(absence: schemas.AbsenceCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    db_absence = models.Absence(
        student_id=absence.student_id,
        date=absence.date,
        lesson=absence.lesson,
        reason=absence.reason,
        school_id=current_user.school_id
    )
    db.add(db_absence)
    db.commit()
    db.refresh(db_absence)
    return db_absence


@router.get("/", response_model=list[schemas.AbsenceOut], dependencies=[Depends(require_role(["teacher", "admin", "parent"]))])
def list_absences(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return db.query(models.Absence).filter(models.Absence.school_id == current_user.school_id).all()
