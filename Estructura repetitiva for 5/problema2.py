suma = 0

for i in range(10):
    numero = int(input("Ingrese un número: "))

    if i >= 5:
        suma += numero

print("La suma de los últimos 5 valores es:", suma)