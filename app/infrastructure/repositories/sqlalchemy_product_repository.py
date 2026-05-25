from typing import List, Optional
from sqlalchemy.orm import Session
from app.domain.entities.product import Product
from app.domain.repositories.product_repository import ProductRepository
from app.infrastructure.database.models import ProductModel

class SqlAlchemyProductRepository(ProductRepository):
    """
    Implementación concreta del repositorio de productos usando SQLAlchemy.
    Realiza el mapeo bidireccional entre Product (Dominio) y ProductModel (Infraestructura/ORM).
    """

    def __init__(self, db_session: Session):
        self.db_session = db_session

    def _to_domain(self, model: ProductModel) -> Product:
        """Convierte un modelo SQLAlchemy ORM a una entidad de dominio Product."""
        return Product(
            id=model.id,
            nombre=model.nombre,
            descripcion=model.descripcion,
            precio=model.precio
        )

    def _to_model(self, entity: Product) -> ProductModel:
        """Convierte una entidad de dominio Product a un modelo SQLAlchemy ORM."""
        return ProductModel(
            id=entity.id,
            nombre=entity.nombre,
            descripcion=entity.descripcion,
            precio=entity.precio
        )

    def create(self, product: Product) -> Product:
        model = self._to_model(product)
        # Aseguramos que el id sea None para que la DB asigne el autoincremental
        model.id = None
        self.db_session.add(model)
        # Hacemos flush para obtener el ID generado sin comprometer la transacción externa
        self.db_session.flush()
        return self._to_domain(model)

    def get_by_id(self, product_id: int) -> Optional[Product]:
        model = self.db_session.query(ProductModel).filter(ProductModel.id == product_id).first()
        if not model:
            return None
        return self._to_domain(model)

    def list_all(self) -> List[Product]:
        models = self.db_session.query(ProductModel).order_by(ProductModel.id).all()
        return [self._to_domain(m) for m in models]

    def update(self, product: Product) -> Product:
        model = self.db_session.query(ProductModel).filter(ProductModel.id == product.id).first()
        if not model:
            raise ValueError(f"Product with ID {product.id} not found.")
        
        model.nombre = product.nombre
        model.descripcion = product.descripcion
        model.precio = product.precio
        
        self.db_session.flush()
        return self._to_domain(model)

    def delete(self, product_id: int) -> bool:
        model = self.db_session.query(ProductModel).filter(ProductModel.id == product_id).first()
        if not model:
            return False
        
        self.db_session.delete(model)
        self.db_session.flush()
        return True
