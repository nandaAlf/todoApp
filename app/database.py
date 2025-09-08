from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

engine = create_engine(
    settings.DATABASE_URL,
    echo=True,
    pool_size=10,          # conexiones simultáneas
    max_overflow=20,       # extra conexiones si se satura
    pool_timeout=30,       # tiempo máximo de espera
    pool_recycle=1800      # reciclar conexiones viejas
)


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency para inyectar sesión en endpoints
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
