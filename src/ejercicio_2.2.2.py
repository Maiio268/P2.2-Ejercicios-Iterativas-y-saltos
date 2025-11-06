# Escribir un programa que pregunte al usuario su edad y muestre por pantalla todos los años que ha cumplido (desde 1 hasta su edad).

def preguntar_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        return edad
    except ValueError:
        print("ERROR. Introduce la edad correctamente.")
        return preguntar_edad()

def calcular_años_cumplidos(edad:int):
    lista_años_cumplidos = []
    for i in range(1, edad+1):  # i guarda el numero de la iteracion por la que va el bucle
        lista_años_cumplidos.append(i)  # guardo cada numero de iteracion en la lista
    return lista_años_cumplidos

def salida(lista_años_cumplidos:list):
    print("Años cumplidos:", lista_años_cumplidos)

def main():
    # Entrada
    edad = preguntar_edad()
    
    # Procesamiento
    lista_años_cumplidos = calcular_años_cumplidos(edad)
    
    # Salida
    salida(lista_años_cumplidos)

if __name__ == "__main__":
    main()
