print("hola este es un programa que consiste en explicarte las palabras de la actualidad  que no entiendas porfavor ")

meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "AGGRO":"ponerse agresivo/enojado",
            "ROFL":"una respuesta a una broma",
            "CREEPY ":"aterrador, siniestro",
            "SHEESH":"ligera desaprobación"
            }
for i in range(5):
    
    word = input("escribe una palabra que no entiendas (¡con mayúsculas!Porfavor)")

    if word in meme_dict.keys():
        print(meme_dict[word])
    else:
        print("pero que sea en mayusculas o talvez no la tengamos")
