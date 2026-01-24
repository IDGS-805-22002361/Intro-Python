'''
Docstring para practica1
operacion de multiplicacion de a x b utilizando sumas
    a=3
    b=4
    salida: 3+3+3+3=12
'''

def multiplicacion(a, b):
    salida = ""
    for i in range(b):
        salida+= str(a)
        if i < b - 1:
            salida+= "+"
    return salida + "=" + str(a * b)

def main():
    a = int(input("Dame el valor de a: "))
    b = int(input("Dame el valor de b: "))
    resultado = multiplicacion(a, b)
    print(resultado)
    
if __name__ == "__main__":
    main()

