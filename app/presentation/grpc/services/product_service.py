import grpc
import logging
from app.presentation.grpc.generated import product_pb2, product_pb2_grpc
from app.infrastructure.database.connection import get_db
from app.infrastructure.repositories.sqlalchemy_product_repository import SqlAlchemyProductRepository
from app.application.use_cases.create_product import CreateProductUseCase
from app.application.use_cases.get_product import GetProductUseCase
from app.application.use_cases.list_products import ListProductsUseCase
from app.application.use_cases.update_product import UpdateProductUseCase
from app.application.use_cases.delete_product import DeleteProductUseCase

logger = logging.getLogger(__name__)

class ProductService(product_pb2_grpc.ProductServiceServicer):
    """
    Controlador/Servicio de Presentación gRPC para la gestión de productos.
    Orquesta los casos de uso abstrayendo la base de datos y la red.
    """

    def CreateProduct(self, request, context):
        logger.info("Recibida petición CreateProduct")
        try:
            with get_db() as db:
                repository = SqlAlchemyProductRepository(db)
                use_case = CreateProductUseCase(repository)
                
                product = use_case.execute(
                    nombre=request.nombre,
                    descripcion=request.descripcion,
                    precio=request.precio
                )
                
                product_msg = product_pb2.ProductMessage(
                    id=product.id,
                    nombre=product.nombre,
                    descripcion=product.descripcion,
                    precio=product.precio
                )
                return product_pb2.ProductResponse(product=product_msg)
                
        except ValueError as e:
            logger.warning(f"Error de validación en CreateProduct: {str(e)}")
            context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            context.set_details(str(e))
            return product_pb2.ProductResponse()
        except Exception as e:
            logger.error(f"Error inesperado en CreateProduct: {str(e)}", exc_info=True)
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details("Error interno del servidor al crear el producto.")
            return product_pb2.ProductResponse()

    def GetProduct(self, request, context):
        logger.info(f"Recibida petición GetProduct para ID: {request.id}")
        try:
            with get_db() as db:
                repository = SqlAlchemyProductRepository(db)
                use_case = GetProductUseCase(repository)
                
                product = use_case.execute(product_id=request.id)
                
                product_msg = product_pb2.ProductMessage(
                    id=product.id,
                    nombre=product.nombre,
                    descripcion=product.descripcion,
                    precio=product.precio
                )
                return product_pb2.ProductResponse(product=product_msg)
                
        except ValueError as e:
            logger.warning(f"Error en GetProduct: {str(e)}")
            if "no fue encontrado" in str(e):
                context.set_code(grpc.StatusCode.NOT_FOUND)
            else:
                context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            context.set_details(str(e))
            return product_pb2.ProductResponse()
        except Exception as e:
            logger.error(f"Error inesperado en GetProduct: {str(e)}", exc_info=True)
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details("Error interno del servidor al obtener el producto.")
            return product_pb2.ProductResponse()

    def ListProducts(self, request, context):
        logger.info("Recibida petición ListProducts")
        try:
            with get_db() as db:
                repository = SqlAlchemyProductRepository(db)
                use_case = ListProductsUseCase(repository)
                
                products = use_case.execute()
                
                product_msgs = [
                    product_pb2.ProductMessage(
                        id=p.id,
                        nombre=p.nombre,
                        descripcion=p.descripcion,
                        precio=p.precio
                    ) for p in products
                ]
                return product_pb2.ListProductsResponse(products=product_msgs)
                
        except Exception as e:
            logger.error(f"Error inesperado en ListProducts: {str(e)}", exc_info=True)
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details("Error interno del servidor al listar los productos.")
            return product_pb2.ListProductsResponse()

    def UpdateProduct(self, request, context):
        logger.info(f"Recibida petición UpdateProduct para ID: {request.id}")
        try:
            with get_db() as db:
                repository = SqlAlchemyProductRepository(db)
                use_case = UpdateProductUseCase(repository)
                
                product = use_case.execute(
                    product_id=request.id,
                    nombre=request.nombre,
                    descripcion=request.descripcion,
                    precio=request.precio
                )
                
                product_msg = product_pb2.ProductMessage(
                    id=product.id,
                    nombre=product.nombre,
                    descripcion=product.descripcion,
                    precio=product.precio
                )
                return product_pb2.ProductResponse(product=product_msg)
                
        except ValueError as e:
            logger.warning(f"Error en UpdateProduct: {str(e)}")
            if "no fue encontrado" in str(e):
                context.set_code(grpc.StatusCode.NOT_FOUND)
            else:
                context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            context.set_details(str(e))
            return product_pb2.ProductResponse()
        except Exception as e:
            logger.error(f"Error inesperado en UpdateProduct: {str(e)}", exc_info=True)
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details("Error interno del servidor al actualizar el producto.")
            return product_pb2.ProductResponse()

    def DeleteProduct(self, request, context):
        logger.info(f"Recibida petición DeleteProduct para ID: {request.id}")
        try:
            with get_db() as db:
                repository = SqlAlchemyProductRepository(db)
                use_case = DeleteProductUseCase(repository)
                
                success = use_case.execute(product_id=request.id)
                
                return product_pb2.DeleteProductResponse(
                    success=success,
                    message=f"Producto con ID {request.id} ha sido eliminado exitosamente."
                )
                
        except ValueError as e:
            logger.warning(f"Error en DeleteProduct: {str(e)}")
            if "no fue encontrado" in str(e):
                context.set_code(grpc.StatusCode.NOT_FOUND)
            else:
                context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            context.set_details(str(e))
            return product_pb2.DeleteProductResponse(success=False, message=str(e))
        except Exception as e:
            logger.error(f"Error inesperado en DeleteProduct: {str(e)}", exc_info=True)
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details("Error interno del servidor al eliminar el producto.")
            return product_pb2.DeleteProductResponse(success=False, message="Error interno del servidor.")
