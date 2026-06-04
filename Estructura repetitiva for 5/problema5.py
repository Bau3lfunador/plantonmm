equilateros = 0
isosceles = 0
escalenos = 0

n = int(input("Cantidad de triángulos: "))

for i in range(n):
    lado1 = int(input("Lado 1: "))
    lado2 = int(input("Lado 2: "))
    lado3 = int(input("Lado 3: "))

    if lado1 == lado2 and lado2 == lado3:
        print("Equilátero")
        equilateros += 1
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("Isósceles")
        isosceles += 1
    else:
        print("Escaleno")
        escalenos += 1

print("Cantidad de equiláteros:", equilateros)
print("Cantidad de isósceles:", isosceles)
print("Cantidad de escalenos:", escalenos)