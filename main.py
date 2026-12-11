from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.database import Base, engine
from app.routers import api, chat
from app import models  # noqa: F401 - registers models with SQLAlchemy

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Virtual Classroom Application", version="1.0.0",
              description="A starter virtual classroom with accounts, classrooms, assignments, attendance and chat.")
app.include_router(api.router)
app.include_router(chat.router)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/", include_in_schema=False)
def home():
    return FileResponse("app/static/index.html")

@app.get("/health")
def health():
    return {"status": "ok"}
