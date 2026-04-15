# Chat Cliente-Servidor con Sockets y SQLite

Trabajo práctico de Programación sobre Redes.

## Descripción
Aplicación básica de chat cliente-servidor desarrollada en Python utilizando sockets TCP.  
El servidor recibe mensajes de múltiples clientes, los almacena en una base de datos SQLite y responde con confirmación incluyendo timestamp.

## Tecnologías utilizadas
- Python 3
- Sockets (TCP/IP)
- SQLite3

## Estructura del proyecto

- `server.py`: servidor que escucha conexiones, recibe mensajes y los guarda
- `client.py`: cliente que envía mensajes al servidor
- `ver_mensajes.py`: script para consultar los mensajes almacenados
- `mensajes.db`: base de datos SQLite
- `log.txt`: registro de mensajes en archivo de texto

## Funcionamiento

1. Ejecutar el servidor:
python server.py
2. Ejecutar uno o más clientes en otra terminal:
python client.py
3. Enviar mensajes desde el cliente.
   - Escribir `éxito` para finalizar la conexión.
   - No se permiten mensajes vacíos.

4. Ver mensajes guardados:
python ver_mensajes.py
## Características

- Conexión por sockets en localhost:5000
- Manejo de múltiples clientes
- Almacenamiento en base de datos SQLite
- Registro adicional en archivo log.txt
- Validación de mensajes vacíos
- Manejo básico de errores

## Autor
Gabriela Aguilera