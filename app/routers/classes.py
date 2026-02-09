from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas, core
from app.core.db import get_db

router = APIRouter(prefix="/classes", tags=["classes"])


@router.get("/", response_model=list[schemas.Class])
def list_classes(db: Session = Depends(get_db), user: models.User = Depends(core.get_current_user)):
    return db.query(models.Class).filter(models.Class.school_id == user.school_id).all()


@router.post("/", response_model=schemas.Class)
def create_class(
    class_in: schemas.ClassCreate,
    db: Session = Depends(get_db),
    _: models.User = Depends(core.require_role(["admin", "teacher"]))
):
    new_class = models.Class(**class_in.dict())
    db.add(new_class)
    db.commit()
    db.refresh(new_class)
    return new_class
