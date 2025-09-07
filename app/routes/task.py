from fastapi import APIRouter, Depends, HTTPException, Security, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app import schemas, database, models
from app.crud import task as task_crud  
from app.auth.jwt import get_current_user

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")
router = APIRouter(
    prefix="/tasks",
    tags=["tasks"],
)

# Crear tarea
@router.post("/", response_model=schemas.TaskOut, status_code=status.HTTP_201_CREATED)
def create_task(
    task: schemas.TaskCreate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(get_current_user)
):
    return task_crud.create_task(db, task, current_user.id)

# Listar todas las tareas del usuario autenticado
@router.get("/", response_model=list[schemas.TaskOut])
def list_tasks(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(get_current_user)
):
    return task_crud.get_tasks(db, current_user.id, skip=skip, limit=limit)

# Obtener una tarea por ID
@router.get("/{task_id}", response_model=schemas.TaskOut)
def get_task(
    task_id: int,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_task = task_crud.get_task(db, task_id, current_user.id)
    if not db_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return db_task

# Actualizar tarea
@router.put("/{task_id}", response_model=schemas.TaskOut)
def update_task(
    task_id: int,
    task_update: schemas.TaskUpdate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_task = task_crud.get_task(db, task_id, current_user.id)
    if not db_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task_crud.update_task(db, db_task, task_update)

# Eliminar tarea
@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_task = task_crud.get_task(db, task_id, current_user.id)
    if not db_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    task_crud.delete_task(db, db_task)
    return None
