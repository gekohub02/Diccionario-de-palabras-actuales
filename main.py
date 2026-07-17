meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            }
meme_dict.update({
    "XD": "Risa",
    "LORE": "Historia de un videojugo o pelicula"
})
word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
if word in meme_dict.keys():
    print("Significa:", meme_dict[word])
else:
    print("Esa palabra no esta en nuestra base de datos :(")
