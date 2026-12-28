def mostrar_opciones_menu():
    print("1) Registrar ingreso ")
    print("2) Registrar gasto")
    print("3) Mostrar movimientos")
    print("4) Consultar balance")
    print("5) Salir")

def registrar_ingreso(movimientos):
    entrada_descripcion=input("Ingrese la descripcion del ingreso: ")
    entrada_importe=int(input("Ingrese el importe: "))
    if entrada_importe >0:
        movimiento = {
        "descripcion": entrada_descripcion,
        "tipo": "ingreso",
        "importe": entrada_importe,
        }
        movimientos.append(movimiento)
    else:
        print("el dato o el importe no puede ser un valor negativo")

def menu(movimientos):
    
    entrada= 0
    while entrada!= 5:
        mostrar_opciones_menu()
        entrada=int(input("Ingrese una opcion: "))
        if entrada == 1:
            registrar_ingreso(movimientos)
            print(movimientos)
        elif entrada == 2:
            print("registrar")
        elif entrada == 3:
            print("mostrar")
        elif entrada == 4:
            print("consultar")
        elif entrada == 5:
            print("salir")
        else:
            print("Opcion invalida")

def main():
    movimientos=[]
    print("Bienvenido a MoneyPy")
    menu(movimientos)

main()