primer = 0
segundo = 0
tercero = 0
cuarto = 0

n = int(input("Cantidad de puntos: "))

for i in range(n):
    x = int(input("Ingrese coordenada x: "))
    y = int(input("Ingrese coordenada y: "))

    if x > 0 and y > 0:
        primer += 1
    elif x < 0 and y > 0:
        segundo += 1
    elif x < 0 and y < 0:
        tercero += 1
    elif x > 0 and y < 0:
        cuarto += 1

print("Primer cuadrante:", primer)
print("Segundo cuadrante:", segundo)
print("Tercer cuadrante:", tercero)
print("Cuarto cuadrante:", cuarto)