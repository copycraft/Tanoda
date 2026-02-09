from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas, core
from app.core.db import get_db

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=list[schemas.User])
def list_users(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(core.get_current_user)
):
    return db.query(models.User).filter(models.User.school_id == current_user.school_id).all()


@router.post("/", response_model=schemas.User)
def create_user(
    user: schemas.UserCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(core.require_role(["admin"]))
):
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
