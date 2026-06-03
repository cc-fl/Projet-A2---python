import socket

tableau_giroscoope = []
# Configuration
# '' signifie que le script écoute toutes les interfaces réseau disponibles
UDP_IP = ""
UDP_PORT = 2055

# Création du socket UDP
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Permet de réutiliser le port immédiatement et d'autoriser le broadcast
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# Liaison du socket au port
sock.bind((UDP_IP, UDP_PORT))

print(f"Écoute des données UDP en cours sur le port {UDP_PORT}...")
'''
try:
    while True:
        # Capture des données (taille du tampon : 1024 octets)
        data, addr = sock.recvfrom(1024)

        # Décodage des données reçues (souvent du texte/CSV ou JSON)
        message = data.decode('utf-8').strip()
        tableau_giroscoope.append(message.split(','))
        print(message)
except KeyboardInterrupt:
    print("\nArrêt du script.")
finally:
    sock.close()'''