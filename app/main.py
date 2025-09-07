from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from app import schemas
from app import database
from . import models, database
from app.routes import auth, user, task

app = FastAPI(title="TODO API")

# Crear tablas en la DB al iniciar
models.Base.metadata.create_all(bind=database.engine)

# Rutas para usuarios, tareas y autenticacion
app.include_router(user.router)
app.include_router(task.router)
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "Bienvenido a la API de TODOs"}


