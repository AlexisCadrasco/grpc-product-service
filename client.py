import os
import sys
import grpc

# Inserción defensiva de la raíz al PATH del sistema de Python
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.presentation.grpc.generated import product_pb2, product_pb2_grpc

def run_client():
    """
    Cliente de pruebas gRPC que invoca secuencialmente cada uno de los métodos RPC expuestos
    por ProductService para validar el funcionamiento completo de la Arquitectura Limpia.
    ASCII-only para prevenir errores de codificación en consolas de Windows.
    """
    print("\n" + "=" * 70)
    print("  CLIENTE gRPC DE PRUEBAS DE PRODUCTOS (CLEAN ARCHITECTURE)")
    print("=" * 70)

    server_address = "localhost:50051"
    print(f"[*] Conectando al microservicio gRPC en {server_address}...")
    
    with grpc.insecure_channel(server_address) as channel:
        # Inicializar el Stub (cliente gRPC)
        stub = product_pb2_grpc.ProductServiceStub(channel)
        
        # --- TAREA 1: CREAR PRODUCTOS ---
        print("\n[+] 1. CREANDO PRODUCTOS DE PRUEBA...")
        
        # Producto 1
        try:
            req1 = product_pb2.CreateProductRequest(
                nombre="Teclado Mecanico RGB",
                descripcion="Teclado mecanico con switches Cherry MX Brown y retroiluminacion RGB",
                precio=89.99
            )
            res1 = stub.CreateProduct(req1)
            p1_id = res1.product.id
            print(f"   [Creado] ID: {p1_id} | {res1.product.nombre} | ${res1.product.precio}")
        except grpc.RpcError as e:
            print(f"   [Error] No se pudo crear el Producto 1: {e.code()} - {e.details()}")
            return

        # Producto 2
        try:
            req2 = product_pb2.CreateProductRequest(
                nombre="Raton Ergonomico Gamer",
                descripcion="Raton inalambrico de alta precision con 20,000 DPI y 8 botones programables",
                precio=54.50
            )
            res2 = stub.CreateProduct(req2)
            p2_id = res2.product.id
            print(f"   [Creado] ID: {p2_id} | {res2.product.nombre} | ${res2.product.precio}")
        except grpc.RpcError as e:
            print(f"   [Error] No se pudo crear el Producto 2: {e.code()} - {e.details()}")
            return


        # --- TAREA 2: CONSULTAR UN PRODUCTO POR ID ---
        print("\n[*] 2. CONSULTANDO UN PRODUCTO POR ID (Producto 1)...")
        try:
            req_get = product_pb2.GetProductRequest(id=p1_id)
            res_get = stub.GetProduct(req_get)
            p = res_get.product
            print(f"   [Encontrado] ID: {p.id}")
            print(f"      Nombre: {p.nombre}")
            print(f"      Precio: ${p.precio:.2f}")
            print(f"      Descripcion: {p.descripcion}")
        except grpc.RpcError as e:
            print(f"   [Error] Al consultar producto: {e.code()} - {e.details()}")


        # --- TAREA 3: ACTUALIZAR UN PRODUCTO ---
        print("\n[*] 3. ACTUALIZANDO INFORMACION DE UN PRODUCTO (Producto 1)...")
        try:
            req_upd = product_pb2.UpdateProductRequest(
                id=p1_id,
                nombre=f"Teclado Mecanico RGB PRO {p1_id}",
                descripcion="Edicion especial mejorada con switches lubricados de fabrica y keycaps PBT",
                precio=109.99
            )
            res_upd = stub.UpdateProduct(req_upd)
            p = res_upd.product
            print(f"   [Actualizado] ID: {p.id}")
            print(f"      Nuevo Nombre: {p.nombre}")
            print(f"      Nuevo Precio: ${p.precio:.2f}")
            print(f"      Nueva Descripcion: {p.descripcion}")
        except grpc.RpcError as e:
            print(f"   [Error] Al actualizar producto: {e.code()} - {e.details()}")


        # --- TAREA 4: LISTAR TODOS LOS PRODUCTOS ---
        print("\n[*] 4. OBTENIENDO LISTADO COMPLETO DE PRODUCTOS EN EL CATALOGO...")
        try:
            req_list = product_pb2.ListProductsRequest()
            res_list = stub.ListProducts(req_list)
            print(f"   [Catálogo] Se encontraron {len(res_list.products)} productos:")
            for p in res_list.products:
                print(f"      - [ID: {p.id}] {p.nombre:<25} | Precio: ${p.precio:<8.2f} | {p.descripcion[:50]}...")
        except grpc.RpcError as e:
            print(f"   [Error] Al listar productos: {e.code()} - {e.details()}")


        # --- TAREA 5: PRUEBA DE ROBUSTEZ - CONTROL DE ERRORES ---
        print("\n[!] 5. PRUEBA DE CONTROL DE ERRORES: CONSULTANDO ID INEXISTENTE...")
        try:
            req_err = product_pb2.GetProductRequest(id=99999)
            stub.GetProduct(req_err)
        except grpc.RpcError as e:
            print(f"   [Error Esperado] Codigo gRPC devuelto: {e.code()}")
            print(f"      Mensaje de detalle: '{e.details()}'")


        # --- TAREA 6: ELIMINAR UN PRODUCTO ---
        print("\n[-] 6. ELIMINANDO UN PRODUCTO (Producto 2)...")
        try:
            req_del = product_pb2.DeleteProductRequest(id=p2_id)
            res_del = stub.DeleteProduct(req_del)
            print(f"   [Eliminado] Respuesta del Servidor: success={res_del.success} | Mensaje: '{res_del.message}'")
        except grpc.RpcError as e:
            print(f"   [Error] Al eliminar producto: {e.code()} - {e.details()}")


        # --- TAREA 7: VERIFICACIÓN DEL CATÁLOGO FINAL ---
        print("\n[*] 7. VERIFICANDO LISTADO DE PRODUCTOS DESPUES DE LA ELIMINACION...")
        try:
            res_list_final = stub.ListProducts(product_pb2.ListProductsRequest())
            print(f"   [Catálogo Final] Se encontraron {len(res_list_final.products)} productos activos:")
            for p in res_list_final.products:
                print(f"      - [ID: {p.id}] {p.nombre:<25} | Precio: ${p.precio:.2f}")
        except grpc.RpcError as e:
            print(f"   [Error] Al listar productos: {e.code()} - {e.details()}")

    print("\n" + "=" * 70)
    print("=== FIN DE LA EJECUCION DEL CLIENTE DE PRUEBAS ===")
    print("=" * 70 + "\n")

if __name__ == "__main__":
    run_client()
