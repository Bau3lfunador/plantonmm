n = int(input("Cantidad de empleados: "))

x = 1
entre100y300 = 0
mas300 = 0
gasto = 0

while x <= n:
    sueldo = float(input("Ingrese sueldo: "))

    if sueldo >= 100 and sueldo <= 300:
        entre100y300 = entre100y300 + 1
    else:
        mas300 = mas300 + 1

    gasto = gasto + sueldo
    x = x + 1

print("Empleados que cobran entre $100 y $300:", entre100y300)
print("Empleados que cobran más de $300:", mas300)
print("Gasto total en sueldos:", gasto)