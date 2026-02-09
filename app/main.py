from fastapi import FastAPI
from app.settings import settings
from app.db import Base, engine

# import all routers
from app.routers import auth, schools, users, grades, absences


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

    return app


# instance of FastAPI to be used by uvicorn
app = create_app()
