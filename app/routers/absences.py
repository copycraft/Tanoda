from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas, core
from app.core.db import get_db

router = APIRouter(prefix="/absences", tags=["absences"])


@router.get("/", response_model=list[schemas.Absence])
def list_absences(db: Session = Depends(get_db), user: models.User = Depends(core.get_current_user)):
    return db.query(models.Absence).filter(models.Absence.school_id == user.school_id).all()


@router.post("/", response_model=schemas.Absence)
def create_absence(
    absence: schemas.AbsenceCreate,
    db: Session = Depends(get_db),
    _: models.User = Depends(core.require_role(["teacher", "admin"]))
):
    new_absence = models.Absence(**absence.dict())
    db.add(new_absence)
    db.commit()
    db.refresh(new_absence)
    return new_absence
