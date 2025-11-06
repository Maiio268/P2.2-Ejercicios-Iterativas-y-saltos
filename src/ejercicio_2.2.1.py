# Escribir un programa que pida al usuario una palabra y la muestre por pantalla 10 veces.

def pedir_palabra():
    palabra = input("Introduce una palabra: ")
    return palabra

def multiplicar_palabra(palabra:str):
    lista_palabras = ""
    for i in range(10):
        lista_palabras += palabra + " "
    return lista_palabras.strip()

def salida(lista_palabras):
    print(lista_palabras)

def main():
    # Entrada
    palabra = pedir_palabra()
    
    # Procesamiento
    lista_palabras = multiplicar_palabra(palabra)
    
    # Salida
    salida(lista_palabras)

if __name__ == "__main__":
    main()
    