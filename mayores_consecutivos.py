"""Lo solucióne creando una lista vaacía en donde se pondrán las sumas, con las entradas organicé
los numeros en una lista, luego la recorro sumando el primer termino con el siguiente, añadiendo esa
suma a la lista vacía, y ya simplemente con max saco el mayor de la lista."""

def mayor_suma():
    entrada = input("Ingrese los numeros a los que quiere verificar la mayor suma de consecutivos: ")
    numeros = entrada.split()
    lista_sumas = []
    for i in range(len(numeros)-1):
        suma = int(numeros[i]) + int(numeros[i+1])
        lista_sumas.append(suma)
    mayor_suma = max(lista_sumas)
    return mayor_suma
        
x = mayor_suma()
print("La mayor suma de consecutivos es:", x)  