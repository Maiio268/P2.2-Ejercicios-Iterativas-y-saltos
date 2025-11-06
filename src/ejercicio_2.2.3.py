# Escribir un programa que pida al usuario un número entero positivo y muestre por pantalla todos los números impares desde 1 hasta ese número separados por comas.

def pedir_numero():
    try:
        n = int(input("Introduce un número entero positivo: "))
        if n > 0:
            return n
        else:
            print("ERROR: No puedes introducir numeros negativos.")
            return pedir_numero()
    except ValueError:
        print("ERROR: Tipo de dato incorrecto.")
        return pedir_numero()
    
def calcular_impares(n:int):
    lista_impares = []
    for i in range(1, n+1):
        if i%2 != 0:
            lista_impares.append(i)
    return lista_impares

def salida(lista_impares:list):
    print("Impares-->", lista_impares)

def main():
    # Entrada
    n = pedir_numero()
    
    # Procesamiento
    lista_impares = calcular_impares(n)
    
    # Salida
    salida(lista_impares)

if __name__ == "__main__":
    main()


