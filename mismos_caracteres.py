"""Se me ocurre utilizar la función sorted para poder ordenar los caracteres de cada
palabra y así de manera sencilla poderlos comparar utilizando un bucle dentro de otro, de manera 
que si la comparación es cierta me agrega esas palabras a una lista en principio vacía"""

def mismos_caracteres():
    entrada = input("Escriba las palabras que quiere saber si tienen los mismos caracteres: ")
    lista_palabras = entrada.split()
    palabras_sm_caracteres = []
    for i in range(len(lista_palabras)):
        for j in range(i + 1, len(lista_palabras)):
            if sorted(lista_palabras[i]) == sorted(lista_palabras[j]):
                palabras_sm_caracteres.append(lista_palabras[i])
                palabras_sm_caracteres.append(lista_palabras[j])
    if not palabras_sm_caracteres:
        return "No hay palabras con los mismos caracteres"           
    return set(palabras_sm_caracteres) #Para que no se repitan las palabras en el resultado.

x = mismos_caracteres()
print(x)