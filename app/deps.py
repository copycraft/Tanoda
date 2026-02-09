from fastapi import Depends, HTTPException, Security
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import jwt, JWTError
from typing import Optional
from app.db import get_db
from app import models, settings

# OAuth2 scheme for token extraction
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
) -> models.User:
    """
    Decode JWT token, fetch the user from DB, enforce school scoping.
    """
    try:
        payload = jwt.decode(
            token,
            settings.settings.JWT_SECRET,
            algorithms=[settings.settings.JWT_ALGORITHM],
        )
        user_id: str = payload.get("sub")
        school_id: str = payload.get("school_id")
        role: str = payload.get("role")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    if not user_id or not school_id:
        raise HTTPException(status_code=401, detail="Invalid token payload")

    user = (
        db.query(models.User)
        .filter(
            models.User.id == user_id,
            models.User.school_id == school_id,
            models.User.active == True,
        )
        .first()
    )

    if not user:
        raise HTTPException(status_code=401, detail="User not found or inactive")

    return user


def require_role(
    allowed_roles: list[str],
):
    """
    Dependency generator to enforce role-based access.
    Usage in endpoints:
    @router.get("/", dependencies=[Depends(require_role(["admin", "teacher"]))])
    """
    def role_checker(user: models.User = Depends(get_current_user)):
        if user.role.value not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail=f"User role '{user.role.value}' not allowed for this action"
            )
        return user

    return role_checker


def get_school_config(
    user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> models.SchoolConfig:
    """
    Fetch the per-school configuration for the current user.
    """
    config = (
        db.query(models.SchoolConfig)
        .filter(models.SchoolConfig.school_id == user.school_id)
        .first()
    )

    if not config:
        raise HTTPException(
            status_code=500,
            detail="School configuration missing. Contact admin."
        )

    return config
