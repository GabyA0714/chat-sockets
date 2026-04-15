import socket
import sqlite3
from datetime import datetime
import threading

def inicializar_socket():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind(("localhost", 5000))
    servidor.listen(5)
    print("Servidor escuchando en localhost:5000")
    return servidor

def inicializar_db():
    conn = sqlite3.connect("mensajes.db", check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS mensajes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            contenido TEXT,
            fecha_envio TEXT,
            ip_cliente TEXT
        )
    """)
    conn.commit()
    return conn

def guardar_mensaje(conn, contenido, ip_cliente):
    cursor = conn.cursor()
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "INSERT INTO mensajes (contenido, fecha_envio, ip_cliente) VALUES (?, ?, ?)",
        (contenido, fecha, ip_cliente)
    )
    conn.commit()

    print(f"[DB] {fecha} | {ip_cliente} | {contenido}")

    with open("log.txt", "a", encoding="utf-8") as f:
        f.write(f"{fecha} | {ip_cliente} | {contenido}\n")

    return fecha

def manejar_cliente(cliente, direccion, conn):
    ip, puerto = direccion
    print(f"Conexión establecida con {ip}:{puerto}")

    while True:
        try:
            mensaje = cliente.recv(1024).decode()

            if not mensaje:
                break

            if mensaje.strip() == "":
                cliente.send("Error: mensaje vacío".encode())
                continue

            if mensaje.lower() == "éxito":
                break

            fecha = guardar_mensaje(conn, mensaje, f"{ip}:{puerto}")
            respuesta = f"Mensaje recibido: {fecha}"
            cliente.send(respuesta.encode())

        except Exception as e:
            print(f"Error con {ip}:{puerto} -> {e}")
            break

    print(f"Conexión cerrada con {ip}:{puerto}")
    cliente.close()

def manejar_conexiones(servidor, conn):
    while True:
        cliente, direccion = servidor.accept()
        hilo = threading.Thread(target=manejar_cliente, args=(cliente, direccion, conn))
        hilo.start()

if __name__ == "__main__":
    try:
        servidor = inicializar_socket()
    except OSError:
        print("Error: el puerto 5000 ya está en uso")
        exit()

    try:
        conn = inicializar_db()
    except sqlite3.Error:
        print("Error: no se pudo acceder a la base de datos")
        exit()

    manejar_conexiones(servidor, conn)