"""
main.py
-------
Programa principal del EJERCICIO 1 - Restaurante "Sabor Criollo".
Registra clientes, los lista, calcula ventas por delivery y valida DNIs duplicados.
"""

from cliente import Cliente
from lista_clientes import ListaClientes


def main():
    # b. Creamos la lista de clientes y registramos al menos 6 clientes,
    #    3 de tipo "Delivery" y 3 de tipo "En Local"
    lista = ListaClientes()

    clientes_iniciales = [
        Cliente("70111222", "Juan Perez Ramos", "Av. Los Alamos 123", "Miraflores",
                "Delivery", 50.00, "A"),
        Cliente("70333444", "Maria Gomez Silva", "Jr. Las Flores 456", "Surco",
                "Delivery", 35.00, "C"),
        Cliente("70555666", "Carlos Ruiz Vega", "Calle Sol 789", "San Isidro",
                "Delivery", 40.00, "B"),
        Cliente("70777888", "Lucia Torres Diaz", "Av. Central 321", "Barranco",
                "En Local", 60.00, "D"),
        Cliente("70999000", "Pedro Salas Rojas", "Jr. Comercio 654", "Chorrillos",
                "En Local", 25.00, "E"),
        Cliente("71222333", "Ana Castro Leon", "Av. Primavera 987", "La Molina",
                "En Local", 70.00, "A"),
    ]

    for c in clientes_iniciales:
        lista.agregar_cliente(c)

    # c. Listar todos los clientes registrados con todos sus atributos y monto final
    lista.listar_clientes()

    # d. Obtener el monto total de ventas generadas por los clientes del servicio delivery
    total_delivery = lista.total_ventas_delivery()
    print(f"\n Total de ventas por Delivery: S/ {total_delivery:.2f}")

    # e. Validacion: no permitir ingresar un cliente cuyo DNI ya esta registrado
    print("\n===== PRUEBA DE VALIDACION DE DNI DUPLICADO =====")
    cliente_repetido = Cliente("70111222", "Otro Nombre", "Otra direccion",
                                "Otro distrito", "Delivery", 45.00, "B")
    lista.agregar_cliente(cliente_repetido)  # Debe rechazarse porque el DNI ya existe


if __name__ == "__main__":
    main()
    