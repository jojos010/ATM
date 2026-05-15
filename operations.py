def login(usuario:str, contraseña:str):
	if usuario == "jojos" and contraseña == "1234":
		print(f"{"=:"*5} Acceso Concedido {"=:"*5}")
		return False
	else:
		print(f"{"*"*10} Datos incorrectos {"*"*10}")
		print(f"{"*"*10} Intente de nuevo {"*"*10}")
		return True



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
	