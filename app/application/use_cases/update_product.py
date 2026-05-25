from app.domain.entities.product import Product
from app.domain.repositories.product_repository import ProductRepository

class UpdateProductUseCase:
    """
    Caso de uso para actualizar un producto existente.
    """
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def execute(self, product_id: int, nombre: str, descripcion: str, precio: float) -> Product:
        if product_id <= 0:
            raise ValueError("El ID del producto debe ser un entero positivo mayor que cero.")
        if not nombre or not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        if precio < 0:
            raise ValueError("El precio del producto no puede ser negativo.")

        # Verificar existencia previa antes de actualizar
        existing_product = self.repository.get_by_id(product_id)
        if not existing_product:
            raise ValueError(f"Producto con ID {product_id} no fue encontrado para actualizar.")

        updated_product = Product(
            id=product_id,
            nombre=nombre.strip(),
            descripcion=descripcion.strip() if descripcion else "",
            precio=precio
        )
        return self.repository.update(updated_product)
