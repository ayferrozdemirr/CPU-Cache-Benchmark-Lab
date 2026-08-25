import socket
import threading

HOST = '127.0.0.1'
PORT = 65432


def handle_client(conn, addr):
    print(f"[YENİ BAĞLANTI] {addr} bağlandı.")
    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break

            message = data.decode('utf-8')
            print(f"[{addr}] Mesaj: {message}")

            response = f"Server Yanıtı: '{message}' mesajınız alındı."
            conn.sendall(response.encode('utf-8'))
    except ConnectionResetError:
        pass
    finally:
        print(f"[BAĞLANTI KOPDU] {addr} ayrıldı.")
        conn.close()


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f"[BAŞLATILDI] Server {HOST}:{PORT} üzerinde dinleniyor...")

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    main()