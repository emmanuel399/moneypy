def mostrar_opciones_menu():
    print("1) Registrar ingreso ")
    print("2) Registrar gasto")
    print("3) Mostrar movimientos")
    print("4) Consultar balance")
    print("5) Salir")


def generar_id(movimientos):
    # 1- verificar si la lista de movimientos esta vacia, si esta vacia, devuelvo el id 1
    # 2- Si no esta vacia, debo obtener el ultimo movimiento y su id, y a ese id aumentarle 1 y devolverlo
    if len(movimientos) == 0:
        return 1
    else:
        # caso
        # 2 movimientos en la lista
        # el ultimo tiene id 2, entonces el nuevo id sera 3
        ultimo_movimiento = movimientos[-1] # obtengo el ultimo movimiento de la lista
        id = ultimo_movimiento["id"] + 1
        return id



def registrar_movimiento(movimientos,tipo):
    descripcion = input("Ingrese la descripción del movimiento: ")
    monto = int(input("Ingrese el importe: "))
    if monto <=0:
        print("entrada no valida")
        return
    diccionario={
        "id":  generar_id(movimientos),
        "descripcion" : descripcion,
        "tipo" : tipo,
        "importe" : monto

    }    
    movimientos.append(diccionario)

def mostrar_movimientos(movimientos):
    if len(movimientos) > (0):
        for e in movimientos:
            print("id: ", e["id"])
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