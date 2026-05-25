from typing import List
from app.domain.entities.product import Product
from app.domain.repositories.product_repository import ProductRepository

class ListProductsUseCase:
    """
    Caso de uso para listar todos los productos registrados.
    """
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def execute(self) -> List[Product]:
        return self.repository.list_all()
