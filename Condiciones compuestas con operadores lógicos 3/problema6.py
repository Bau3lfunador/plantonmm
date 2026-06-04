sueldo = float(input("Ingrese el sueldo: "))
antiguedad = int(input("Ingrese los años de antigüedad: "))

if sueldo < 500 and antiguedad >= 10:
    aumento = sueldo * 0.20
    sueldo_final = sueldo + aumento
    print("Sueldo a pagar:", sueldo_final)
else:
    if sueldo < 500 and antiguedad < 10:
        aumento = sueldo * 0.05
        sueldo_final = sueldo + aumento
        print("Sueldo a pagar:", sueldo_final)
    else:
        print("Sueldo a pagar:", sueldo)
