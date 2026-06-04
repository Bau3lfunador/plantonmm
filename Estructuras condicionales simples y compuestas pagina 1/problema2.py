nota1=int(input('ingrese el primera nota: '))
nota2=int(input('ingrese la segunda nota: '))
nota3=int(input('ingrese la tercer nota: '))

promedio=(nota1+nota2+nota3)/3
print(promedio)
if promedio>=7:
	print('Promocionado')
else:
	print('Fin')