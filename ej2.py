import os 
os.system("cls")


def nombre():
    print("Hola, mi nombre es Mateo")
    
nombre()    

def edad(messi):
    print(f"Tengo {messi} años")

edad("18")    

def suma(a, b):
    return a + b

resultado = suma(5, 3)
print(f"La suma es: {resultado}")


def multiplicacion(a, b):
    return a * b

resultado_mult = multiplicacion(4, 6)
print(f"La multiplicación es: {resultado_mult}")


x = int(input("Ingrese un número: "))
y = int(input("Ingrese otro número: "))

def calcular(x, y):
    suma = x + y
    resta = x - y
    multiplicacion = x * y
    
    
    return suma, resta, multiplicacion

suma, resta, multiplicacion = calcular(x, y)
print(f"Suma: {suma}, Resta: {resta}, Multiplicación: {multiplicacion}")