from app.domain.entities.product import Product
from app.domain.repositories.product_repository import ProductRepository

class GetProductUseCase:
    """
    Caso de uso para consultar un producto por su ID.
    """
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def execute(self, product_id: int) -> Product:
        if product_id <= 0:
            raise ValueError("El ID del producto debe ser un entero positivo mayor que cero.")
            
        product = self.repository.get_by_id(product_id)
        if not product:
            raise ValueError(f"Producto con ID {product_id} no fue encontrado.")
            
        return product
