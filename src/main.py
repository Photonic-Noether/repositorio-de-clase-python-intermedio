import tools

cliente = None
while True:
    print(tools.mensaje_menu)
    eleccion = int(input("Que quieres hacer?\n\t> "))
    if eleccion == 1:
        cliente = tools.menu_conexion()
    elif eleccion == 2:
        tools.consultar_info(cliente)
    else:
        print("Ninguna opcion valida seleccionada")
        break
