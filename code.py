#Cajero automático
#El usuario debe elegir entre : consultar saldo, retirar dinero, depositar dinero
#valida que no retire mas de lo que tiene
#usa funciones para cada accion
#un loop for o while que permita segur operando hasta que le usuario decida salir
print("CAJERO AUTOMÁTICO")
saldo_inicial = 0
activo_login = True
while activo_login:
	try:
		print("Ingrese el saldo inicial: ")
		saldo_inicial = float(input())
		if saldo_inicial < 0:
			print("Ingrese un numero mayor a cero")
		else:
			activo_login = False
	except ValueError:
		print("Ingrese un valor correcto")

activo = True
while activo:
	try:
		print("1.Consultar Saldo\n2.Retirar dinero\n3.Depositar dinero\n4.Salir")
		opcion = int(input())
		if opcion == 1:
			print(f"Tu saldo actual es: {saldo_inicial}")
		elif opcion == 2:
			retiro = float(input("Cuanto dinero desea retirar?: "))
			if retiro > saldo_inicial:
				print("No puedes retirar mas dinero del que tienes")
			else:
				saldo_inicial -= retiro
		elif opcion == 3:
			deposito = float(input("Cuanto dinero desea depositar?: "))
			saldo_inicial += deposito
		elif opcion == 4:
			print("Saliendo del sistema...")
			activo = False
		else:
			print("Ingrese un valor correcto")
	except ValueError:
		print("Ingrese un valor correcto")
		

