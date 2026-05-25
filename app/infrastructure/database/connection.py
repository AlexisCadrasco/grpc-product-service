from contextlib import contextmanager
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.core.config.settings import settings

# engine con pool_pre_ping para reconectar automáticamente si la conexión se cae
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=False  # Cambiar a True para ver las sentencias SQL en consola en desarrollo
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

@contextmanager
def get_db():
    """
    Context manager para el manejo seguro de sesiones de base de datos.
    Asegura commits automáticos, rollbacks en caso de excepciones y el cierre de la conexión.
    """
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()
