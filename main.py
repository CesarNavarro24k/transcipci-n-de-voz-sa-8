import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time
duration = 5
sample_rate = 44100
max_errores = 3 
puntaje = 0
errores = 0 


palabras_por_nivel = {
"facil": ["gato" , "perro", "manzana", "leche", "sol"],
"medio":["platano", "escuela", "amigo", "ventana", "amarillo"],
"dificil": ["tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion"]
}

print("Bienvenido al juego de pronuncia correcto!")
nivel = input("Elige tu nivel de dificultad: facil/medio/dificil:").lower()

while nivel not in palabras_por_nivel:
    print("Nivel no encontrado, coloca un nivel correcto")
    nivel = input("Elige tu nivel de dificultad: facil/medio/dificil:").lower()

palabra_elegida =palabras_por_nivel[nivel]
random.shuffle(palabra_elegida) 
print(f"Has escogido jugar en el nivel: {nivel.capitalize()}")
print("Veras una palabra en español, debes pronunciarla en ingles")
recognizer = sr.Recognizer()
translator = Translator() 
for palabra in palabra_elegida:
    time.sleep(3)
    print(f"La palabra es: {palabra}")
    print("pronuncia en ingles la palabra que acabes de ver!")
    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16",
        device=2
    )
    sd.wait()
    wav.write("resultado.wav", sample_rate, recording)
    print("La grabación está lista, estamos reconociendo lo que dijiste...")
    try:
        with sr.AudioFile("resultado.wav") as source:
            audio = recognizer.record(source)
            text = recognizer.recognize_google(audio, language="es-LA").lower()
            print("Tú dijiste:", text)
            translated = translator.translate(text, dest="en").text.lower()
            if text == translated:
                puntaje += 1
                print("Has pronunciado la palabra bien")
            else:
                errores += 1 
                print(f"No esta bien, la palabra correcta es {translated}")
            if errores >= max_errores:
                print("El juego ha terminado, te has equivocado 3 veces")
                break 
    except sr.UnknownValueError:
        print("No te pudimos entender")
    except sr.RequestError as e:
        print(f"Error en el servicio de {e}")
        break 
print(f"Felicidades por jugar nuestro juego, tu puntuacion es {puntaje}")
