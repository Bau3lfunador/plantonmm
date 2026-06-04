mayores = 0
menores = 0
x = 1

while x <= 10:
    nota = int(input("Ingrese una nota: "))

    if nota >= 7:
        mayores = mayores + 1
    else:
        menores = menores + 1

    x = x + 1

print("Alumnos con nota mayor o igual a 7:", mayores)
print("Alumnos con nota menor a 7:", menores)