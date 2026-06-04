x = int(input("Ingrese la coordenada x: "))
y = int(input("Ingrese la coordenada y: "))

if x > 0 and y > 0:
    print("Primer cuadrante")
else:
    if x < 0 and y > 0:
        print("Segundo cuadrante")
    else:
        if x < 0 and y < 0:
            print("Tercer cuadrante")
        else:
            print("Cuarto cuadrante")