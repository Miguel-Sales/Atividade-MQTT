import socket
import time
import random

BROKER_HOST = "localhost"
BROKER_PORT = 1883
TOPIC = "servidor/temperatura"

def gerar_temperatura():
    return round(random.uniform(25.0, 85.0), 2)

def publicar_temperatura():
    while True:
        temperatura = gerar_temperatura()
        mensagem = f"PUBLISH:{TOPIC}:{temperatura}"
        
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect((BROKER_HOST, BROKER_PORT))
                s.sendall(mensagem.encode())
                print(f"[PUBLISH] Temperatura publicada: {temperatura}°C")
        except ConnectionRefusedError:
            print("[ERRO] Não foi possível conectar ao broker.")
        
        time.sleep(5)

if __name__ == "__main__":
    publicar_temperatura()
