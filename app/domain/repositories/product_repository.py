from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.entities.product import Product

class ProductRepository(ABC):
    @abstractmethod
    def create(self, product: Product) -> Product:
        """Persiste un nuevo producto y retorna la entidad creada (incluyendo su ID generado)."""
        pass

    @abstractmethod
    def get_by_id(self, product_id: int) -> Optional[Product]:
        """Recupera un producto por su ID. Retorna None si no existe."""
        pass

    @abstractmethod
    def list_all(self) -> List[Product]:
        """Retorna una lista de todos los productos."""
        pass

    @abstractmethod
    def update(self, product: Product) -> Product:
        """Actualiza un producto existente y retorna la entidad actualizada."""
        pass

    @abstractmethod
    def delete(self, product_id: int) -> bool:
        """Elimina un producto por su ID. Retorna True si fue eliminado, False en caso contrario."""
        pass
