cantidad_superficie = 0

n = int(input("Ingrese la cantidad de triángulos: "))

for i in range(n):
    base = float(input("Ingrese la base: "))
    altura = float(input("Ingrese la altura: "))

    superficie = (base * altura) / 2

    print("Base:", base)
    print("Altura:", altura)
    print("Superficie:", superficie)

    if superficie > 12:
        cantidad_superficie += 1

print("Cantidad de triángulos con superficie mayor a 12:", cantidad_superficie)