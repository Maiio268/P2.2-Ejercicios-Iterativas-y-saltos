# Escribir un programa que pida al usuario un número entero positivo y muestre por pantalla la cuenta atrás desde ese número hasta cero separados por comas.

def pedir_numero():
    try:
        n = int(input("Introduce un numero entero positivo: "))
        if n > 0:
            return n
        else:
            return pedir_numero()
    except ValueError:
        return pedir_numero()

def calcular_cuenta_atras(n:int):
    lista_cuenta_atras = []
    for i in range(n, -1, -1):  # Preguntar sobre los parámetros del range
        lista_cuenta_atras.append(i)
    return lista_cuenta_atras

def salida(lista_cuenta_atras:list):
    print("Cuenta atras:", lista_cuenta_atras)

def main():
    # Entrada
    n = pedir_numero()
    
    # Procesamiento
    lista_cuenta_atras = calcular_cuenta_atras(n)
    
    # Salida
    salida(lista_cuenta_atras)

if __name__ == "__main__":
    main()