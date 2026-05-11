from fastapi import FastAPI

from app.db.database import Base, engine
from app.routes.auth_routes import router
from app.models import user

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(router)


@app.get("/")
def home():
    return {"message": "Auth Service Running"}