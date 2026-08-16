import xmlrpc.client

if __name__ == "__main__":
    proxy = xmlrpc.client.ServerProxy("http://127.0.0.1:8000", allow_none=True)

    print(f"[CLIENTE] ejecuta la funcion suma")
    print("Resultado: ", proxy.suma(3,4))