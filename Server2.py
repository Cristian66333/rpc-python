from xmlrpc.server import SimpleXMLRPCServer

def suma(a, b):
    print(f"[SERVIDOR] suma {a}, {b}")
    return a+b

if __name__ == "__main__":
    host = "127.0.0.1"
    port = 8000

    server = SimpleXMLRPCServer((host,port), allow_none=True)
    server.register_function(suma,"suma")

    print(f"[SERVIDOR] escuchando sobre el puerto {port}")
    server.serve_forever()
