import xmlrpc.client

if __name__ == "__main__":
    proxy = xmlrpc.client.ServerProxy("http://172.20.10.14:8000", allow_none=True)

    # Estas llamadas parecen locales, pero son remotas (RPC)
    print("[CLIENTE] Llamando sumar(5, 3)...")
    print("Resultado:", proxy.sum(5, 3))

    print("\n[CLIENTE] Llamando saludar('Clase de Redes')...")
    print("Resultado:", proxy.greeting("Clase de Redes"))

    print("\n[CLIENTE] Llamando dividir(10, 2)...")
    print("Resultado:", proxy.divide(10, 2))

    print("\n[CLIENTE] Llamando dividir(10, 0) para ver error remoto...")
    try:
        print("Resultado:", proxy.divide(10, 0))
    except xmlrpc.client.Fault as e:
        print("Error RPC recibido del servidor:")
        print("  faultCode:", e.faultCode)
        print("  faultString:", e.faultString)
