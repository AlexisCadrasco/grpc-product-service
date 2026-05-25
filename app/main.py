import os
import sys
import logging
from concurrent import futures
import grpc

# Inserción defensiva de la raíz del espacio de trabajo al PATH del sistema de Python
# Esto permite la ejecución portable tanto mediante 'python app/main.py' como 'python -m app.main'
root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

from app.core.config.settings import settings
from app.infrastructure.database.connection import engine, Base
from app.presentation.grpc.generated import product_pb2_grpc
from app.presentation.grpc.services.product_service import ProductService

# Configuración de registro de eventos (Logging) profesional
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("gRPCServer")

def serve():
    logger.info("=== Iniciando Microservicio de Productos (gRPC) ===")
    
    # 1. Inicialización de la base de datos (DDL Auto-create)
    logger.info("Verificando existencia y estructura de las tablas en PostgreSQL...")
    try:
        # Crea la tabla 'products' si no existe
        Base.metadata.create_all(bind=engine)
        logger.info("Base de datos inicializada correctamente.")
    except Exception as e:
        logger.critical(f"No se pudo conectar o inicializar PostgreSQL: {e}", exc_info=True)
        sys.exit(1)

    # 2. Configuración y creación del servidor gRPC
    # Usamos un ThreadPoolExecutor de 10 trabajadores para manejar concurrencia nativa
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    
    # Registrar el servicio de productos en el servidor
    product_pb2_grpc.add_ProductServiceServicer_to_server(ProductService(), server)
    
    # Enlazar al puerto configurado en .env
    address = f"[::]:{settings.GRPC_PORT}"
    server.add_insecure_port(address)
    logger.info(f"Servidor enlazado de forma insegura (insecure) en {address}")
    
    # 3. Arrancar el servidor
    server.start()
    logger.info(f"¡Servidor gRPC escuchando activamente en el puerto {settings.GRPC_PORT}!")
    
    try:
        # Bloquea el hilo principal esperando terminación
        server.wait_for_termination()
    except KeyboardInterrupt:
        logger.info("Señal de interrupción de teclado recibida (Ctrl+C). Apagando de forma ordenada...")
        # Detiene el servidor permitiendo 5 segundos de gracia para terminar peticiones activas
        server.stop(grace=5)
        logger.info("Servidor gRPC detenido de manera segura.")

if __name__ == "__main__":
    serve()
