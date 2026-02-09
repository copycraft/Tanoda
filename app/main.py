from fastapi import FastAPI
from app.core.db import Base, engine
from app.config import settings

from app.routers import auth, schools, users, grades, absences
from app.routers import timetable


def create_app() -> FastAPI:
    """
    Creates and configures the FastAPI app
    """
    # FastAPI app
    app = FastAPI(
        title=settings.APP_NAME,
        debug=settings.DEBUG
    )

    # create all tables in the DB
    Base.metadata.create_all(bind=engine)

    # register routers
    app.include_router(auth.router)
    app.include_router(schools.router)
    app.include_router(users.router)
    app.include_router(grades.router)
    app.include_router(absences.router)
    app.include_router(timetable.router)

    return app

app = create_app()
