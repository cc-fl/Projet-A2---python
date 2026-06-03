import sounddevice as sd
import numpy as np
volume = 0
duree_recup = 50 #en milisecondes pour être cohérent avec la sélection sur l'appli pour le téléphone
sample_rate = 44100
taille_bloc = int(duree_recup * sample_rate / 1000)

def callback(indata,frames, time, status):
    global volume #Modification de volume dans la variable
    if status:
        print("Status: OK")
    rms = np.sqrt(np.mean(indata ** 2)) #Récupération de la l'intensité du volume
    volume = int(rms * 1000) #Conversion en volume


def start_audio(): #Lancement de la recherche de données
    stream = sd.InputStream(
        device=1,
        channels=1,
        samplerate=sample_rate,
        blocksize=taille_bloc,
        callback=callback
    )

    stream.start()
    return stream

