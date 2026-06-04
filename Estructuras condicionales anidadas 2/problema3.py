num = int(input("Ingrese un número entero positivo: "))

if num < 10:
    print("Tiene 1 cifra")
else:
    if num < 100:
        print("Tiene 2 cifras")
    else:
        if num < 1000:
            print("Tiene 3 cifras")
        else:
            print("Error: el número tiene más de 3 cifras")