from funciones import retirar_dinero , consultar_saldo , depositar_dinero , autenticacion
opcion = None
saldo = float(1000)

print("="*60)
print("CAJERO BANCOLOMBIA".center(60))
print("="*60)

autenticacion()

while opcion != 4:
 print("="*60)
 print("SELECCIONE SU TRANSACCION".center(60))
 print("="*60)
 print("1. Consultar saldo")
 print("2. Retirar dinero")
 print("3. Depositar dinero")
 print("4. Salir")

 print("-"*60)

 opcion = int(input("Que accion desea realizar?: "))
 if opcion == 1:
         consultar_saldo(saldo)
 elif opcion == 2:
         saldo = retirar_dinero(saldo)
 elif opcion == 3:
        saldo = depositar_dinero(saldo)
 else:
    print("Las opciones disponibles son entre 1 y 4") 
print("\nHasta luego!")