from xmlrpc.server import SimpleXMLRPCServer

def sumar(a, b):
    print(f"[SERVIDOR] sumar({a}, {b})")
    return a + b

def saludar(nombre):
    print(f"[SERVIDOR] saludar({nombre})")
    return f"Hola, {nombre}! (desde el servidor)"

def dividir(a, b):
    print(f"[SERVIDOR] dividir({a}, {b})")
    if b == 0:
        # En XML-RPC, se puede lanzar una excepción y el cliente la recibe
        raise ValueError("No se puede dividir por cero")
    return a / b

if __name__ == "__main__":
    host = "127.0.0.1"
    puerto = 8000

    server = SimpleXMLRPCServer((host, puerto), allow_none=True)
    server.register_function(sumar, "sumar")
    server.register_function(saludar, "saludar")
    server.register_function(dividir, "dividir")

    print(f"[SERVIDOR] Escuchando en http://{host}:{puerto}")
    print("[SERVIDOR] Funciones disponibles: sumar, saludar, dividir")
    server.serve_forever()
