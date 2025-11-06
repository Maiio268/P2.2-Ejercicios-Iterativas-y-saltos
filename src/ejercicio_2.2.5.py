# Escribir un programa que pregunte al usuario una cantidad a invertir, el interés anual y el número de años, 
# y muestre por pantalla el capital obtenido en la inversión cada año que dura la inversión.

'''
# Formula para calcular El capital tras un año.
amount *= 1 + interest / 100
# En donde:
# - amount: Cantidad a invertir
# - interest: Interes porcentual anual 
'''
def preguntar_cantidad():
    try:
        cantidad = float(input("Introduce una cantidad a invertir: "))
        return cantidad
    except ValueError:
        return preguntar_cantidad()

def preguntar_interes():
    try:
        interes = float(input("Introduce el interes anual: "))
        return interes
    except ValueError:
        return preguntar_interes()

def preguntar_años():
    try:
        años = int(input("Introduce los años: "))
        return años
    except ValueError:
        return preguntar_años()

def calcular_capital(cantidad:float, años:int, interes:float):
    lista_capitales_cada_año = []
    for i in range(1, años+1):
        capital = cantidad * 1 + interes / 100
        lista_capitales_cada_año.append(capital)
    return lista_capitales_cada_año

def salida(lista_capitales_cada_año:list):
    print("Capital obtenido en la inversión cada año que dura la inversión -->", lista_capitales_cada_año)

def main():
    # Entrada
    cantidad = preguntar_cantidad()
    interes = preguntar_interes()
    años = preguntar_años()

    # Procesamiento
    lista_capitales_cada_año = calcular_capital(cantidad, años, interes)
    
    # Salida
    salida(lista_capitales_cada_año)

if __name__ == "__main__":
    main()