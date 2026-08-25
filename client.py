import socket

HOST = '127.0.0.1'
PORT = 65432


def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))
        print(f"[BAĞLANDI] Server'a bağlanıldı ({HOST}:{PORT}). Çıkmak için 'exit' yazın.")

        while True:
            msg = input("Mesajınız: ")
            if msg.lower() == 'exit':
                break

            client.sendall(msg.encode('utf-8'))
            response = client.recv(1024)
            print(f"[SERVER]: {response.decode('utf-8')}")

    except ConnectionRefusedError:
        print("[HATA] Server'a bağlanılamadı. Server'ın açık olduğundan emin olun.")
    finally:
        client.close()
        print("[KAPANDI] Bağlantı sonlandırıldı.")


if __name__ == "__main__":
    main()