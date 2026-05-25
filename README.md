# Microservicio de Gestión de Productos gRPC en Python (Arquitectura Limpia & SOLID)

Este proyecto implementa un backend completo de nivel empresarial/académico para la gestión de productos, utilizando **Python 3.10+**, **gRPC**, **Protocol Buffers** y **PostgreSQL** local como motor de persistencia mediante **SQLAlchemy ORM**.

El desarrollo se fundamenta de manera rigurosa en los principios de **Clean Architecture (Arquitectura Limpia)** y los principios **SOLID**, garantizando un total desacoplamiento entre las reglas de negocio, la capa de persistencia y el canal de comunicación gRPC.

---

## 📖 Conceptos Fundamentales

### ¿Qué es gRPC?
**gRPC** (gRPC Remote Procedure Calls) es un framework de RPC de código abierto y alto rendimiento desarrollado originalmente por Google. Facilita la comunicación directa entre aplicaciones cliente y servidor como si se tratara de llamadas a funciones locales.
- **Protocolo de red:** Utiliza de forma nativa **HTTP/2**, permitiendo ventajas críticas de rendimiento como multiplexación de peticiones sobre una sola conexión TCP, compresión de cabeceras y streaming bidireccional continuo.
- **Tipado fuerte:** La interfaz se define rígidamente antes de programar mediante Protocol Buffers.

### ¿Qué es Protocol Buffers (Protobuf)?
**Protocol Buffers** es el serializador y lenguaje de definición de interfaz (IDL) desarrollado por Google. Permite definir la estructura de los datos (mensajes) y la firma de los servicios RPC en archivos legibles con extensión `.proto`.
- **Compilación:** Mediante el compilador `protoc`, este esquema `.proto` se traduce de manera automática a código fuente optimizado en múltiples lenguajes (en nuestro caso, Python).
- **Eficiencia:** Serializa la información en un formato binario extremadamente compacto y veloz de transmitir y procesar, a diferencia de los formatos textuales legibles como JSON o XML.

### Diferencias Clave: REST vs. gRPC

| Característica | REST (Representational State Transfer) | gRPC (gRPC Remote Procedure Call) |
| :--- | :--- | :--- |
| **Protocolo Base** | HTTP/1.1 (generalmente) | HTTP/2 (exclusivo) |
| **Formato de Carga** | Texto Plano (JSON, XML, HTML) | Binario compacto (Protocol Buffers) |
| **Definición de API** | Opcional (OpenAPI / Swagger) | Obligatoria y estricta (`.proto`) |
| **Modelo de Contrato**| Basado en Recursos (URIs) y Verbos (GET, POST) | Basado en Procedimientos/Servicios (Métodos RPC) |
| **Streaming** | Difícil (requiere WebSockets o SSE) | Nativo (Unidireccional y Bidireccional) |
| **Generación de Código** | Mediante herramientas de terceros (OpenAPI Codegen) | Nativa e integrada con el IDL (`protoc`) |
| **Caso de Uso Común** | Integraciones públicas, Web Frontends a Backend | Comunicación Backend-to-Backend / Microservicios |

---

## 🏗️ Arquitectura del Proyecto

El microservicio está estructurado respetando la **Clean Architecture**, dividiendo el código en cuatro círculos concéntricos de responsabilidad:

```text
grpc-productos/
│
├── app/
│   ├── domain/                  # 1. Capa de Dominio (Reglas e Interfaces puras)
│   │   ├── entities/
│   │   │   └── product.py       # Entidad pura 'Product'
│   │   └── repositories/
│   │       └── product_repository.py  # Interfaz del Repositorio (Abstracto)
│   │
│   ├── application/             # 2. Capa de Aplicación (Casos de Uso)
│   │   └── use_cases/
│   │       ├── create_product.py
│   │       ├── get_product.py
│   │       ├── list_products.py
│   │       ├── update_product.py
│   │       └── delete_product.py
│   │
│   ├── infrastructure/          # 3. Capa de Infraestructura (Persistencia, ORM)
│   │   ├── database/
│   │   │   ├── connection.py    # Conexión a PostgreSQL y Session manager transaccional
│   │   │   └── models.py        # Modelos ORM de SQLAlchemy (ProductModel)
│   │   └── repositories/
│   │       └── sqlalchemy_product_repository.py # Impl. concreta del Repositorio
│   │
│   ├── presentation/            # 4. Capa de Presentación (Transporte gRPC)
│   │   └── grpc/
│   │       ├── services/
│   │       │   └── product_service.py # Controlador Servicer gRPC
│   │       └── generated/       # Archivos auto-generados por Protobuf
│   │           ├── __init__.py  # Auto-resolución de sys.path de gRPC
│   │           ├── product_pb2.py
│   │           └── product_pb2_grpc.py
│   │
│   ├── proto/
│   │   └── product.proto        # Esquema original de Protocol Buffers
│   │
│   ├── core/                    # Configuración Global
│   │   └── config/
│   │       └── settings.py      # Tipado seguro de entorno con Pydantic Settings
│   │
│   └── main.py                  # Servidor de producción gRPC
│
├── compile_proto.py             # Script portable de compilación .proto
├── client.py                    # Script cliente gRPC de pruebas
├── requirements.txt             # Dependencias del proyecto
├── .env                         # Configuración local de entorno (PostgreSQL)
└── README.md                    # Manual de documentación y ejecución
```

### Principios SOLID Aplicados
- **Dependency Inversion (DIP):** El Servidor gRPC y los Casos de Uso no conocen la existencia de SQLAlchemy ni PostgreSQL. Dependen estrictamente de la interfaz abstracta `ProductRepository` del dominio. La inyección de dependencias se realiza en tiempo de ejecución.
- **Single Responsibility (SRP):** Cada caso de uso realiza exactamente una acción del ciclo CRUD. La conexión a base de datos se abre de manera atómica por petición usando un context manager que garantiza liberar conexiones (evitando fugas).
- **Mapeo Bidireccional:** Para asegurar que la base de datos sea un detalle, la capa de infraestructura realiza mapeos explícitos entre el modelo ORM (`ProductModel`) y la entidad de negocio (`Product`).

---

## 🚀 Guía de Instalación y Ejecución

### Requisitos Previos
- **Python 3.10 o superior** instalado.
- **PostgreSQL** instalado y ejecutándose localmente.
- Una base de datos vacía creada en PostgreSQL con el nombre `productos_db1` (o el nombre que prefieras configurar).

---

### Paso 1: Configurar Variables de Entorno

Crea el archivo `.env` en la raíz del proyecto y ajusta los valores de tu conexión a PostgreSQL local:

```env
DATABASE_URL=postgresql://postgres:TU_CONTRASEÑA@localhost:5432/productos_db1
GRPC_PORT=50051
```

---

### Paso 2: Instalar Dependencias

Abre una terminal en la raíz del proyecto e instala las dependencias necesarias:

```bash
pip install -r requirements.txt
```

---

### Paso 3: Compilar Esquemas Protobuf

El proyecto incluye un script portable en Python (`compile_proto.py`) que llama internamente al compilador `protoc` de `grpcio-tools`. Para compilar tu archivo `product.proto` ejecuta:

```bash
python compile_proto.py
```

*Esto autogenerará los archivos `product_pb2.py`, `product_pb2.pyi` y `product_pb2_grpc.py` en la ruta `app/presentation/grpc/generated/`.*

---

### Paso 4: Iniciar el Servidor gRPC

Para arrancar el servidor gRPC que escuchará peticiones en el puerto `50051`, ejecuta:

```bash
python app/main.py
```

> 💡 **Nota de robustez:** Al arrancar el servidor por primera vez, este detectará de forma automática que la tabla `products` no existe en PostgreSQL y **la creará de forma transparente** gracias al DDL de SQLAlchemy integrado en el arranque del servidor.

---

### Paso 5: Ejecutar el Cliente de Prueba

Con el servidor gRPC en ejecución, abre **otra terminal** en la raíz del proyecto y ejecuta el script cliente de prueba para validar el catálogo CRUD:

```bash
python client.py
```

El cliente realizará de forma automática la siguiente secuencia imprimiendo los resultados por consola:
1. **Creará** dos productos en la base de datos PostgreSQL a través del canal gRPC.
2. **Consultará** los datos del primer producto por su ID.
3. **Actualizará** el precio y la descripción de este primer producto.
4. **Listará** todos los productos activos en el catálogo.
5. **Probará el control de errores:** Intentará buscar un ID de producto que no existe y mostrará la traducción al código de estado de error de gRPC (`NOT_FOUND`).
6. **Eliminará** el segundo producto por su ID.
7. **Verificará** el listado final, confirmando que la eliminación fue exitosa en PostgreSQL.
