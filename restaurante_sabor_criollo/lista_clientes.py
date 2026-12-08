"""
lista_clientes.py
------------------
Clase que gestiona la lista de clientes registrados en el restaurante.
"""

from cliente import Cliente


class ListaClientes:
    def __init__(self):
        self.clientes = []  # Lista que almacenara objetos Cliente

    def existe_dni(self, dni):
        """Valida si un DNI ya fue registrado previamente."""
        for cliente in self.clientes:
            if cliente.dni == dni:
                return True
        return False

    def agregar_cliente(self, cliente: Cliente):
        """
        Agrega un cliente a la lista, siempre y cuando su DNI
        no este previamente registrado.
        """
        if self.existe_dni(cliente.dni):
            print(f" No se pudo registrar: el DNI {cliente.dni} ya existe en el sistema.")
            return False
        else:
            self.clientes.append(cliente)
            print(f" Cliente con DNI {cliente.dni} registrado correctamente.")
            return True

    def listar_clientes(self):
        """Muestra todos los clientes registrados con todos sus atributos y su monto final."""
        print("\n===== LISTADO DE CLIENTES REGISTRADOS =====")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for i, cliente in enumerate(self.clientes, start=1):
            print(f"\nCliente #{i}")
            print(cliente)

    def total_ventas_delivery(self):
        """Calcula el monto total generado por los clientes con servicio Delivery."""
        total = 0
        for cliente in self.clientes:
            if cliente.tipo_servicio.strip().lower() == "delivery":
                total += cliente.calcular_monto_final()
        return total