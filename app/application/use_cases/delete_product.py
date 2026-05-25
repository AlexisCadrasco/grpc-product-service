from app.domain.repositories.product_repository import ProductRepository

class DeleteProductUseCase:
    """
    Caso de uso para eliminar un producto.
    """
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def execute(self, product_id: int) -> bool:
        if product_id <= 0:
            raise ValueError("El ID del producto debe ser un entero positivo mayor que cero.")

        # Verificar existencia antes de intentar eliminar
        existing_product = self.repository.get_by_id(product_id)
        if not existing_product:
            raise ValueError(f"Producto con ID {product_id} no fue encontrado para eliminar.")

        return self.repository.delete(product_id)
