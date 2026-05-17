
saldo = float(1000)

def autenticacion():    
    intentos = 4   
    for i in range(intentos):
        intentos -= 1
        pin = input("Ingrese su PIN de autenticacion: ")
        print("-"*60)
        if pin == "0904":
           print("Bienvenido!")
           input("Presione ENTER para ir al menu: \n")
           break
        else:
           print("\nEl PIN ingresado es incorrecto, intente nuevamente")
           print(f"Te quedan {intentos} intentos")
           if intentos == 0:
            print("\nYa no quedan mas intentos, intente mas tarde")
            exit()  

def consultar_saldo(saldo):
         print("="*60)
         print("CONSULTAR SALDO".center(60))
         print("="*60)
         print(f"saldo disponible: ${saldo}".upper())
         print("-"*60)
         input("Presione ENTER para volver al menu: ")
         return saldo

def retirar_dinero(saldo):   
         print("="*60)
         print("RETIRAR DINERO".center(60))
         print("="*60)
         retiro = float(input("Cuanto dinero desea retirar?:\n"))
         if retiro > saldo:
              print("\nNo tienes saldo suficiente".upper())
         else:
          saldo -= retiro
          print(f"Usted a retirado: {retiro}".upper())
          print("-"*60)
         input("Presione ENTER para volver al menu:\n ")
         return saldo

def depositar_dinero(saldo):
        print("="*60)
        print("DEPOSITAR DINERO".center(60))
        print("="*60)
        deposito = float(input("Cuanto dinero desea depositar: "))
        saldo += deposito
        if deposito < 0:
             print("\nNO ES POSIBLE INGRESAR UN NUMERO NEGATIVO")
        else: 
           print(f"Usted a depositado: {deposito}".upper())
           print("-"*60)
        input("Presione ENTER para volver al menu: ")   
        return saldo