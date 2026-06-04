suma_maniana = 0
suma_tarde = 0
suma_noche = 0

for i in range(5):
    edad = int(input("Edad turno mañana: "))
    suma_maniana += edad

for i in range(6):
    edad = int(input("Edad turno tarde: "))
    suma_tarde += edad

for i in range(11):
    edad = int(input("Edad turno noche: "))
    suma_noche += edad

prom_maniana = suma_maniana / 5
prom_tarde = suma_tarde / 6
prom_noche = suma_noche / 11

print("Promedio mañana:", prom_maniana)
print("Promedio tarde:", prom_tarde)
print("Promedio noche:", prom_noche)

if prom_maniana > prom_tarde and prom_maniana > prom_noche:
    print("El turno mañana tiene el promedio mayor")
elif prom_tarde > prom_noche:
    print("El turno tarde tiene el promedio mayor")
else:
    print("El turno noche tiene el promedio mayor")