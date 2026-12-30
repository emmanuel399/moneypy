def mostrar_opciones_menu():
    print("1) Registrar ingreso ")
    print("2) Registrar gasto")
    print("3) Mostrar movimientos")
    print("4) Consultar balance")
    print("5) Salir")


def registrar_movimiento(movimientos,tipo):
    descripcion = input("Ingrese la descripción del movimiento: ")
    monto = int(input("Ingrese el importe: "))
    if monto <=0:
        print("entrada no valida")
        return
    diccionario={
        "descripcion" : descripcion,
        "tipo" : tipo,
        "importe" : monto

    }    
    movimientos.append(diccionario)


def menu(movimientos):
    
    entrada= 0
    while entrada!= 5:
        mostrar_opciones_menu()
        entrada=int(input("Ingrese una opcion: "))
        if entrada == 1:
            registrar_movimiento(movimientos, "ingreso")
            print(movimientos)
        elif entrada == 2:
            registrar_movimiento(movimientos, "gasto")
            print(movimientos)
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