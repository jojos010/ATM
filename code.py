#Cajero automático
#El usuario debe elegir entre : consultar saldo, retirar dinero, depositar dinero
#valida que no retire mas de lo que tiene
#usa funciones para cada accion
#un loop for o while que permita segur operando hasta que le usuario decida salir
print(f"{"="*10}CAJERO AUTOMÁTICO{"="*10}")
saldo_inicial = 0
activo_login = True
while activo_login:
	try:
		print("\nIngrese el saldo inicial: ")
		saldo_inicial = float(input())
		if saldo_inicial < 0:
			print(f"{"*"*10} Ingrese un numero mayor a cero {"*"*10}")
		else:
			activo_login = False
	except ValueError:
		print(f"{"*"*10} Ingrese un valor correcto {"*"*10}")

activo = True
while activo:
	try:
		print(f"{"="*10}CAJERO AUTOMÁTICO{"="*10}")
		print("1.Consultar Saldo\n2.Retirar dinero\n3.Depositar dinero\n4.Salir")
		opcion = int(input())
		if opcion == 1:
			print(f"{"="*5} Tu saldo actual es: {saldo_inicial} {"="*5}")
		elif opcion == 2:
			retiro = float(input("Cuanto dinero desea retirar?: "))
			if retiro > saldo_inicial:
				print(f"{"*"*10} No puedes retirar mas dinero del que tienes {"*"*10}")
			else:
				print("\n")
				saldo_inicial -= retiro
				print(f"{"=:"*5} Saldo retirado exitosamente {"=:"*5}")

		elif opcion == 3:
			deposito = float(input("Cuanto dinero desea depositar?: "))
			saldo_inicial += deposito
			print("\n")
			print(f"{"=:"*5} Saldo depositado exitosamente {"=:"*5}")
		elif opcion == 4:
			print(f"{"*"*10} Saliendo del sistema... {"*"*10}")
			activo = False 
		else:
			print(f"{"*"*10} Ingrese un valor correcto {"*"*10}")
	except ValueError:
		print(f"{"*"*10} Ingrese un valor correcto {"*"*10}")
		
		

