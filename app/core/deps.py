from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from typing import List
from app.models.models import User, SchoolConfig
from app.core.db import get_db
from app.config.settings import settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)) -> User:
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
        user_id: str = payload.get("sub")
        school_id: str = payload.get("school_id")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = db.query(User).filter(User.id==user_id, User.school_id==school_id, User.active==True).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user

def require_role(allowed_roles: List[str]):
    def role_checker(user: User = Depends(get_current_user)):
        if user.role.value not in allowed_roles:
            raise HTTPException(status_code=403, detail="Insufficient role")
        return user
    return role_checker

def get_school_config(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> SchoolConfig:
    config = db.query(SchoolConfig).filter(SchoolConfig.school_id==user.school_id).first()
    if not config:
        raise HTTPException(status_code=500, detail="School config missing")
    return config
