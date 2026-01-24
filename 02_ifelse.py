num1=3
num2=7

if num1 > num2:
    x=0
    print("El numero {} es mayor que {}".format(num1, num2))
    if num1!=num2:
        print("Los numeros no son iguales")
    else:
        print("Los numeros son iguales")
else:
    x=1
    print("El numero {1} es mayor que {0}".format(num1, num2))

