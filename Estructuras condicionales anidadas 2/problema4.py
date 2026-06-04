total = int(input("Ingrese la cantidad total de preguntas: "))
correctas = int(input("Ingrese la cantidad de respuestas correctas: "))

porcentaje = (correctas * 100) / total

if porcentaje >= 90:
    print("Nivel máximo")
else:
    if porcentaje >= 75:
        print("Nivel medio")
    else:
        if porcentaje >= 50:
            print("Nivel regular")
        else:
            print("Fuera de nivel")