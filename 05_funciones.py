def funcion1():
    print("Hola mundo")
    
def funcion2(a, b):
    suma=a + b
    print("La suma de {} + {} = {}".format(a, b, suma))

def funcion3(a, b):
    return a + b

# funcion1()
# funcion2(5, 3)
# print(funcion3(5, 3))

def main():
    funcion1()
    funcion2(2,4)
    resultado=funcion3(2, 4)
    print("El resultado de la funcion3 es: {}".format(resultado))
    
if __name__ == "__main__":
    main()