import socket
import threading

BROKER_HOST = "localhost"
BROKER_PORT = 1883
TOPIC = "servidor/temperatura"

def escutar_mensagens(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                break
            print(f"[SUBSCRIBE] Mensagem recebida: {data.decode().strip()}")
        except:
            break

def inscrever_no_topico():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((BROKER_HOST, BROKER_PORT))
        subscribe_msg = f"SUBSCRIBE:{TOPIC}"
        s.sendall(subscribe_msg.encode())

        thread = threading.Thread(target=escutar_mensagens, args=(s,))
        thread.start()
        thread.join()

if __name__ == "__main__":
    inscrever_no_topico()
