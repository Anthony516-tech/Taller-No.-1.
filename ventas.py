# Creamos el menú en bucle con opciones:
opciones = ["Crear nueva venta", "Listar ventas", "Buscar por ID", "Modificar", "Eliminar", "Calcular totales (ingreso total)", "Salir"]
ventas = []

# Función para crear una nueva venta:
def crear_venta(id, producto, cantidad, precio_unitario):
    
    # Creamos el registro de la nueva venta:
    nueva_venta = [id, producto, cantidad, precio_unitario]
    print(f"La nueva venta almacenada es: {nueva_venta}")

    # Almacenamos la nueva venta en la lista:
    ventas.append(nueva_venta)


# Función para listar las ventas:
def listar_ventas():
    print(" A continuación se mostrarán las ventas: \n")

    if len(ventas) > 0:
        # Ciclo para imprimir todos los registros de ventas:
        for venta in ventas:
            print(venta, "\n")
    
    else:
        print("Todavía no hay ninguna venta registrada. \n")


# Función para buscar una venta por su ID:
def buscar_ID(id):

    # Ciclo para buscar la venta entre las ventas almacenadas:
    for i, venta in enumerate(ventas):
        
        # Condicional que compara el ID a buscar con el ID actual:
        if venta[0] == id:
            return i, venta
    
    return None


# Función para modificar una venta:
def modificar_venta():

    # Obtenemos el ID de la venta que se desea buscar:
    id = int(input(print("Ingrese el ID de la venta que desea modificar: ")))

    # Aplicamos la función de buscar una venta por su ID:
    venta = buscar_ID(id=id)

    if venta:

        posicion = venta[0]
        registro = venta[1]
        print(f"El registro que se desea modificar es: {registro} \n")

        # Establecemos el campo que desea modificar:
        modificacion = int(input(print("Ingrese el número del campo que desea modificar [(1) id, (2) producto, (3) cantidad, (4) precio_unitario]: ")))
        valor = input(print(f"\nIngrese el valor con que desea modificar el campo número {modificacion}: "))

        # Modificamos el campo:
        registro[modificacion - 1] = valor
        print(f"\nEl registro con la modificación aplicada queda así: {registro} \n")
        
        # Modificamos la venta:
        ventas[posicion] = registro

    else:
        print(f"No se encontró el registro de la venta con ID {id} \n")


while True:
    print("\n¿Que desea realizar? \n")

    for i, opcion in enumerate(opciones):
        print(f"Opción {i+1}: {opcion} \n")

    seleccion = int(input(print("Ingrese el número de la opción que desea realizar: \n")))
    print(f"La opción elegida es: {seleccion} \n")

    funcion = seleccion - 1

    if funcion == 0:
        
        # Obtenemos los datos de la nueva venta:
        producto = input("Ingrese el nombre del producto de la venta: ")
        cantidad = int(input("Ingrese la cantidad de la venta: "))
        precio_unitario = int(input("Ingrese el ID de la venta: "))
        print("\n")

        # Le otorgamos un nuevo ID a la venta:
        ultimo_ID = len(ventas)
        nuevo_ID = ultimo_ID + 1

        # Aplicamos la función para la creación de una nueva venta:
        crear_venta(id=nuevo_ID, producto=producto, cantidad=cantidad, precio_unitario=precio_unitario)

    elif funcion == 1:
            
        # Aplicamos la función para listar las ventas:
        listar_ventas()

    elif funcion == 2:

        # Obtenemos el ID de la venta que se desea buscar:
        id = int(input(print("Ingrese el ID de la venta que desea buscar: ")))

        # Aplicamos la función de buscar una venta por su ID:
        venta = buscar_ID(id=id)
        registro = venta[1]

        if venta:
            print("\nEl registro de la venta ha sido encontrado: \n")
            print(registro, "\n")

        else:
            print(f"No se encontró el registro de la venta con ID {id} \n")

    elif funcion == 3:

        # Aplicamos la función para modificar la venta:
        modificar_venta()
