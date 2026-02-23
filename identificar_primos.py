"""Aquí lo plantee haciendo una funcion que verifique si un numero es primo, con un bucle que revise los
numeros que vayan de dos hasta el numero, si en ese bucle encuentra un numero que sea divisor del primer
numero, no será primo, ya con eso es crear la entrada oprganizarla en una lista y recorrer cada parte
verificandola con la función ya creada"""


def primos():
    def es_primo(x:int) -> bool:
        if x < 2:
            return False #Porque menores a 2 no son primos asi que no entran
        else:
            for i in range(2, x):
                if x % i == 0:
                    return False
        return True
    entrada =input("Ingrese los numeros que quiere verificar si son primos: ")
    listado_numeros = entrada.split()
    for i in listado_numeros:
        numero = int(i)
        if es_primo(numero):        
            print("el numero", numero, "es primo")
        
primos()          
