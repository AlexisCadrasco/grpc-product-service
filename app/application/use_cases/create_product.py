from app.domain.entities.product import Product
from app.domain.repositories.product_repository import ProductRepository

class CreateProductUseCase:
    """
    Caso de uso para crear un producto.
    Valida las reglas de negocio y delega la persistencia al repositorio.
    """
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def execute(self, nombre: str, descripcion: str, precio: float) -> Product:
        if not nombre or not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        if precio < 0:
            raise ValueError("El precio del producto no puede ser negativo.")
        
        product = Product(
            id=None,
            nombre=nombre.strip(),
            descripcion=descripcion.strip() if descripcion else "",
            precio=precio
        )
        return self.repository.create(product)
