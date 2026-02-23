"""Aquí dentro de la función del palindromo se me ocurrio crear otra que primero me invierta la palabra, sin
(slicing), lo que hace es recorrer la palabra e ir poniendo cada caracter en una cadena avcia, con eso cada 
nuevo caracter se pone adelante del anterior, permitiendome invertir de manera sencilla. Y así luego
compararla con la original, determinando así si si lo es o no."""


def es_palindromo():
    def invertir(texto):
        t = ''
        for simbolo in texto:
            t = simbolo + t
        return t
    palabra = input("Ingrese una palabra para verificar si es palindromo: ")
    minpalabra = palabra.lower() #Para no tener problemas con las mayusculas
    palabra_invertida = invertir(minpalabra)
    if minpalabra == palabra_invertida:
        return "La palabra es un palindromo"
    else:
        return "La palabra no es un palindromo"
    
prueba = es_palindromo()
print(prueba)