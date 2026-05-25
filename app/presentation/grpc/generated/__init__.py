import os
import sys

# Agrega dinámicamente este directorio al PATH del sistema de Python.
# Esto asegura que las importaciones internas auto-generadas (ej: import product_pb2)
# funcionen perfectamente independientemente de cómo se importe este paquete.
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
