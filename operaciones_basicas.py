"""Para este ejercicio simplemente tuve que organizar lo que pedí en la entrada en una lista para 
asignar el tipo de variable que para los dos primeros numeros es int, y la operación es una cadena, con eso
simplemente era realizar las operaciones segun cada caso."""


def operar():
    entrada = input("Ingrese los numeros que quiere operar y que operación(+,-,*,/) ej: 5 + 2: ")
    numero_1, operacion, numero_2 = entrada.split()
    numero_1 = int(numero_1)
    numero_2 = int(numero_2)
    if operacion == "+":
        resultado = numero_1 + numero_2
    elif operacion == "-":
        resultado = numero_1 - numero_2
    elif operacion == "*":
        resultado = numero_1 * numero_2
    elif operacion == "/":
        resultado = numero_1 / numero_2
    else:
        print("Esta operación no es válida")
        return None
    return  resultado
    
x = operar()
print("El resultado de la operación es:", x)
    