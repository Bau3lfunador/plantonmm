n = int(input("¿Cuántos números ingresará?: "))

x = 1
pares = 0
impares = 0

while x <= n:
    valor = int(input("Ingrese un número: "))

    if valor % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

    x = x + 1

print("Cantidad de números pares:", pares)
print("Cantidad de números impares:", impares)