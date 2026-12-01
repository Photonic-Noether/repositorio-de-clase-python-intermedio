import client

mensaje_menu = """
APP PARA COMUNICARSE CON UNA API
--------------------------------

1. Crear la conexion
2. Consultar la info de la conexion

"""


def menu_conexion():
    url = input("Dame la url: ")  # https://zenquotes.io/api
    endpoint = input("Dame el endpoint: ")
    opciones = {}
    while True:
        si_no = input("Quieres darme alguna opcion?\n(y/n)\t> ")
        if si_no.lower() in ("y", "yes", "si"):
            opcion = input("Dame la opcion: ")
            valor = input("Dame el valor de esta opcion: ")
            opciones[opcion] = valor
        else:
            break
    cliente_api = client.ApiClient(url)
    cliente_api.set_endpoint(endpoint)
    cliente_api.contexto = opciones
    return cliente_api


def consultar_info(cliente):
    if cliente:
        print("\n" + cliente.get_info())
        input("\nPresiona una tecla para volver al menu\n")
