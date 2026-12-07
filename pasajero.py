from datetime import datetime

class Pasajero:
    def __init__(self, nombre, numero_pasaporte, nacionalidad):
        self.nombre = nombre
        self.numero_pasaporte = numero_pasaporte
        self.nacionalidad = nacionalidad
        self.reservaciones = []

    def agregar_reservacion(self, reservacion):
        self.reservaciones.append(reservacion)

class Reservacion:
    def __init__(self, numero_asiento, fecha_str, precio_boleto, tripulante, pasajero):
        self.numero_asiento = numero_asiento

        # Control de excepciones requerido(try/except/else/finally)
        try:
            self.fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
        except ValueError as e:
            print(f"Error en formato de fecha: {e}. Se asignara la fecha actual.")
            self.fecha = datetime.now()
        else:
            print(f"Fecha {fecha_str} procesada correctamente.")
        finally:
            print("Control de fecha de reservacion finalizado.")

        self.precio_boleto = precio_boleto
        self.tripulante = tripulante
        self.pasajero = pasajero