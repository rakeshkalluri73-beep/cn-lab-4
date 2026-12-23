import socket

host = '127.0.0.1'
port = 12345

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((host, port))
        server.listen()

        print("Echo Server is waiting for connection...")

        while True:
            conn, addr = server.accept()
            print("Connected by:", addr)

            with conn:
                while True:
                    data = conn.recv(1024)
                    if not data:
                        break

                    message = data.decode()
                    print("Client:", message)
                    conn.sendall(data)

                    if message.lower().strip() == "exit":
                        break
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.close()

    print("Server closed.")


if __name__ == "__main__":
    main()