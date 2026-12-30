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

def mostrar_movimientos(movimientos):
    if len(movimientos) > (0):
        for e in movimientos:
            print("descripcion: ", e["descripcion"])
            print("tipo: ", e["tipo"])
            print("importe: ", e["importe"])
            print()
    else:
        print("Lista vacia")
def menu(movimientos):
    
    entrada= 0
    while entrada!= 5:
        mostrar_opciones_menu()
        entrada=int(input("Ingrese una opcion: "))
        if entrada == 1:
            registrar_movimiento(movimientos, "ingreso")
            
        elif entrada == 2:
            registrar_movimiento(movimientos, "gasto")
        elif entrada == 3:
            mostrar_movimientos(movimientos)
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