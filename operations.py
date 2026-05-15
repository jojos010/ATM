def mostrar_saldo(saldo:float):
	print("\n")
	print(f"{"="*5} Tu saldo actual es: {saldo} {"="*5}")

def retirar (saldo:float, monto:float):
	if monto > saldo:
		print("No se puede retirar mas dinero del que tienes")
		return saldo
	else:
		print("\n")
		print(f"{"=:"*5} Saldo retirado exitosamente {"=:"*5}")
		return saldo - monto

def depositar(saldo:float,monto:float):  
	if monto < 0:
		print("Numero no valido")
		return saldo
	else:
		print("\n")
		print(f"{"=:"*5} Saldo depositado exitosamente {"=:"*5}")
		return saldo + monto
	