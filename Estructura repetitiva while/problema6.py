suma1 = 0
suma2 = 0

x = 1
while x <= 15:
    valor = int(input("Ingrese un valor para la lista 1: "))
    suma1 = suma1 + valor
    x = x + 1

x = 1
while x <= 15:
    valor = int(input("Ingrese un valor para la lista 2: "))
    suma2 = suma2 + valor
    x = x + 1

if suma1 > suma2:
    print("Lista 1 mayor")
else:
    if suma2 > suma1:
        print("Lista 2 mayor")
    else:
        print("Listas iguales")