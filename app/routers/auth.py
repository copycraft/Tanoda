from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app import models, schemas, auth
from uuid import UUID

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=schemas.UserOut)
def register(user: schemas.UserCreate, school_id: UUID, db: Session = Depends(get_db)):
    """
    Register a new user under a given school
    """
    existing = db.query(models.User).filter(
        models.User.email == user.email,
        models.User.school_id == school_id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    db_user = models.User(
        email=user.email,
        password_hash=auth.hash_password(user.password),
        role=user.role,
        school_id=school_id
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@router.post("/login", response_model=schemas.Token)
def login(data: schemas.UserLogin, db: Session = Depends(get_db)):
    """
    Authenticate a user by email + password + school_code
    """
    school = db.query(models.School).filter(models.School.code == data.school_code).first()
    if not school:
        raise HTTPException(status_code=404, detail="School not found")

    user = db.query(models.User).filter(
        models.User.email == data.email,
        models.User.school_id == school.id
    ).first()

    if not user or not auth.verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token_data = {
        "sub": str(user.id),
        "role": user.role.value,
        "school_id": str(user.school_id)
    }
    token = auth.create_access_token(token_data)
    return schemas.Token(access_token=token)
