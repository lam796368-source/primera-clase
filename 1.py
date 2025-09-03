
meme_dict = {
    "CRINGE": "Algo que da pena ajena o es súper raro",
    "LOL": "Una risa rápida por algo gracioso",
    "XD": "Risa exagerada, más que un LOL",
    "BRO": "Forma de decirle a un amigo como si fueran panas",
    "WHAT A SIGMA": "Cuando pasa algo que te deja loco",
    "ORA": "Expresión poderosa de ataque (referencia a anime como JoJo)",
    "NPC": "Persona que parece que no piensa por sí misma",
    "GOOFY": "Alguien actuando de forma tonta pero graciosa",
    "RIZZ": "Tener mucho carisma o encanto para ligar",
    "SKIBIDI": "Palabra viral sin sentido que se usa para bromear"
}

print("BIENVENIDO AL DICCIONARIO MÁS ÉPICO DEL UNIVERSO MEME")
print("Escribe una palabra en MAYÚSCULAS para ver su significado.\n")

for i in range(5):
    palabra = input("{}. ¿Qué palabra moderna quieres saber? ".format(i+1)).strip().upper()

    if palabra in meme_dict:
        print("{}: {}\n".format(palabra, meme_dict[palabra]))
    else:
        print("'{}' no esta en el diccionario... pero suena interesante\n".format(palabra))

print("¡Gracias por usar el diccionario, maquina! Sigue aprendiendo el lenguaje de los dioses del internet.")
