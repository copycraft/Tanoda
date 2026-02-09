from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas, core
from app.core.db import get_db

router = APIRouter(prefix="/schools", tags=["schools"])


@router.get("/", response_model=list[schemas.School])
def list_schools(db: Session = Depends(get_db)):
    return db.query(models.School).all()


@router.post("/", response_model=schemas.School)
def create_school(
    school: schemas.SchoolCreate,
    db: Session = Depends(get_db),
    _: models.User = Depends(core.require_role(["admin"]))
):
    new_school = models.School(**school.dict())
    db.add(new_school)
    db.commit()
    db.refresh(new_school)
    return new_school
