from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app import schemas, models
from app.deps import require_role

router = APIRouter(prefix="/schools", tags=["schools"])


@router.post("/", response_model=schemas.SchoolOut, dependencies=[Depends(require_role(["admin"]))])
def create_school(school: schemas.SchoolCreate, db: Session = Depends(get_db)):
    existing = db.query(models.School).filter(models.School.code == school.code).first()
    if existing:
        raise HTTPException(status_code=400, detail="School code already exists")

    db_school = models.School(name=school.name, code=school.code)
    db.add(db_school)
    db.commit()
    db.refresh(db_school)

    # create default school config
    from app.models import SchoolConfig
    config = SchoolConfig(school_id=db_school.id)
    db.add(config)
    db.commit()

    return db_school
