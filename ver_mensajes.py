import sqlite3

def mostrar_mensajes():
    try:
        conn = sqlite3.connect("mensajes.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM mensajes")
        registros = cursor.fetchall()

        print("Mensajes guardados:\n")
        for fila in registros:
            print(f"ID: {fila[0]} | Contenido: {fila[1]} | Fecha: {fila[2]} | Cliente: {fila[3]}")

        conn.close()
    except sqlite3.Error:
        print("Error al acceder a la base de datos")

if __name__ == "__main__":
    mostrar_mensajes()