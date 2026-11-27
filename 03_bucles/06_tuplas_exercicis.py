# 📝 Exercicis sobre tuples

# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.

ciutats = ("Sabadell", "Castellar", "Granollers", "Sant Quirze", "Sant Cugat")
print(ciutats[1])
print(ciutats[-2])

# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.

numeros = (1, 2, 3, 3, 3, 3, 4, 5)
vegades = numeros.count(3)
print(f"El numero 3 apareix {vegades} vegades")

# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.

def ordenar_tupla(tupla):
    return tuple(sorted(tupla))

numeros_desordenats = (10, 9, 8, 7, 6, 5)
numeros_ordenats = ordenar_tupla(numeros_desordenats)
print(numeros_ordenats)