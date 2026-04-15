import socket

def cliente_chat():
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect(("localhost", 5000))
        print("Conectado al servidor. Escribe mensajes ('éxito' para salir).")
    except Exception as e:
        print("No se pudo conectar al servidor:", e)
        return

    while True:
        mensaje = input(">> ")

        if mensaje.strip() == "":
            print("No se puede enviar un mensaje vacío")
            continue

        cliente.send(mensaje.encode())

        if mensaje.lower() == "éxito":
            print("Desconectando...")
            break

        try:
            respuesta = cliente.recv(1024).decode()
            print("Servidor:", respuesta)
        except:
            print("Error al recibir respuesta")
            break

    cliente.close()

if __name__ == "__main__":
    cliente_chat()
