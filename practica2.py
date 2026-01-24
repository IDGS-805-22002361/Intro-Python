'''
Docstring para practica2
Crear un programa que tenga un menu con las siguientes opciones:
1. suma
2. resta
3. multiplicacion
4. division
5. salir

'''

import os
import time

def suma(a, b):
    return a + b
def resta(a, b):
    return a - b
def multiplicacion(a, b):
    return a * b
def division(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Division por cero"

def get_number(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("Entrada no valida. Por favor ingresa un numero.")
        return get_number(prompt)
            

def limpiar_pantalla():
    os.system('cls')
    
def pausa():
    input("Presiona Enter para continuar...")
    
def menu():
    print("Menu de Operaciones:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")
    print("5. Salir")
    opcion = input("Selecciona una opcion (1-5): ")
    return opcion

def main():
    while True:
        limpiar_pantalla()
        opcion = menu()
        
        if opcion not in ['1', '2', '3', '4', '5']:
            print("Opcion no valida. Intenta de nuevo.")
            pausa()
            # main()
            continue
        
        if opcion == '5':
            print("Saliendo del programa...")
            break
        
        # a = float(input("Dame el valor de a: "))
        # b = float(input("Dame el valor de b: "))
        a = get_number("Dame el valor de a: ")
        b = get_number("Dame el valor de b: ")
        
        # switch
        match opcion:
            case '1':
                resultado = suma(a, b)
                operacion = "suma"
            case '2':
                resultado = resta(a, b)
                operacion = "resta"
            case '3':
                resultado = multiplicacion(a, b)
                operacion = "multiplicacion"
            case '4':
                resultado = division(a, b)
                operacion = "division"

        print("El resultado de la {} entre {} y {} es: {}".format(operacion, a, b, resultado))
        pausa()
    
    
if __name__ == "__main__":
    main()
    