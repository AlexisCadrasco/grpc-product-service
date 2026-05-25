from sqlalchemy import Column, Integer, String, Float
from app.infrastructure.database.connection import Base

class ProductModel(Base):
    """
    Modelo ORM de SQLAlchemy para la tabla de productos.
    Mapea directamente a la base de datos PostgreSQL.
    """
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    descripcion = Column(String(255), nullable=True)
    precio = Column(Float, nullable=False)
