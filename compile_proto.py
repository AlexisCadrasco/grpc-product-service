import os
import subprocess
import sys

def compile_protobuf():
    """
    Compila el archivo product.proto a código de Python utilizando grpc_tools.protoc.
    """
    print("Iniciando compilación de Protocol Buffers...")
    
    # Directorios de entrada y salida
    proto_dir = "app/proto"
    output_dir = "app/presentation/grpc/generated"
    proto_file = f"{proto_dir}/product.proto"
    
    # Asegurar que el directorio de salida existe
    if not os.path.exists(output_dir):
        print(f"Creando directorio de salida: {output_dir}")
        os.makedirs(output_dir, exist_ok=True)
    
    # Comando para ejecutar la compilación
    # -I especifica el directorio de búsqueda de archivos .proto
    # --python_out especifica dónde guardar los mensajes serializados
    # --pyi_out genera las sugerencias de tipado (.pyi)
    # --grpc_python_out especifica dónde guardar el stub/servidor del servicio
    command = [
        sys.executable, "-m", "grpc_tools.protoc",
        f"-I{proto_dir}",
        f"--python_out={output_dir}",
        f"--pyi_out={output_dir}",
        f"--grpc_python_out={output_dir}",
        proto_file
    ]
    
    print(f"Ejecutando: {' '.join(command)}")
    
    try:
        # Ejecutamos el comando
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        print("¡Compilación completada exitosamente!")
        if result.stdout:
            print(result.stdout)
    except subprocess.CalledProcessError as e:
        print("Ocurrió un error al compilar los archivos proto:", file=sys.stderr)
        print(e.stderr, file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print("Error: No se encontró el compilador de gRPC. ¿Está instalado 'grpcio-tools'?", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    compile_protobuf()
