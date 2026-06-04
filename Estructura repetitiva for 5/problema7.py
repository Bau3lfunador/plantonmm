negativos = 0
positivos = 0
multiplos15 = 0
suma_pares = 0

for i in range(10):
    valor = int(input("Ingrese un valor: "))

    if valor < 0:
        negativos += 1

    if valor > 0:
        positivos += 1

    if valor % 15 == 0:
        multiplos15 += 1

    if valor % 2 == 0:
        suma_pares += valor

print("Cantidad de negativos:", negativos)
print("Cantidad de positivos:", positivos)
print("Cantidad de múltiplos de 15:", multiplos15)
print("Suma de números pares:", suma_pares)