n = int(input("¿Cuántas personas ingresará?: "))

x = 1
suma = 0

while x <= n:
    altura = float(input("Ingrese la altura: "))
    suma = suma + altura
    x = x + 1

promedio = suma / n

print("La altura promedio es:", promedio)