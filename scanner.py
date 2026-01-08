import socket
import time

# --- CONFIGURACION ---
# bien, aqui pongo la ip que quiero revisar, uso la mia por ahora

IP_OBJETIVO = "127.0.0.1" 

# estos son los puertos que me interesa checar, simplemente los comunes
# 80 web, 443 web segura, 22 ssh, etc
PUERTOS = [21, 22, 80, 443, 3389, 8080]

def checar_puerto(ip, puerto):
    # al parecer asi se crea el socket para conectar
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # le pongo poco tiempo de espera, sino se tarda años
    s.settimeout(0.5)
    
    # intento conectar, si me da 0 es que paso, si no, esta cerrado
    resultado = s.connect_ex((ip, puerto))
    
    if resultado == 0:
        print(f"[+] El puerto {puerto} esta ABIERTO")
    else:
        # no me interesa tanto si esta cerrado pero igual lo imprimo
        print(f"[-] Puerto {puerto} cerrado")
    
    # cierro la conexion para limpiar
    s.close()

# --- AQUI CORRE EL PROGRAMA ---
print(f"Bien, iniciando escaneo en: {IP_OBJETIVO}")

for p in PUERTOS:
    checar_puerto(IP_OBJETIVO, p)

print("Listo, termino el escaneo")