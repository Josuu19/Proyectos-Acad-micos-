from excepciones import ErrorReservacion


class Avion:
    def __init__(self, numero_matricula, modelo, capacidad_pasajeros):
        self.numero_matricula = numero_matricula
        self.modelo = modelo
        self.capacidad_pasajeros = capacidad_pasajeros

class BaseAerea:
    def __init__(self, nombre, numero_hangares):
        self.nombre = nombre
        self.numero_hangares = numero_hangares
        self.aviones = []  # Composicion

    def agregar_avion(self, avion):
        self.aviones.append(avion)

class Aerolinea:
    def __init__(self, nombre, codigo_iata):
        self.nombre = nombre
        self.codigo_iata = codigo_iata
        self.bases_aereas = []
        self.pasajeros = []

    def agregar_base_aerea(self, base):
        self.bases_aereas.append(base)

    def registrar_pasajero(self, pasajero):
        self.pasajeros.append(pasajero)

    # c) Polimorfismo para mostrar datos especificos de tripulantes
    def listar_informacion_completa(self):
        print(f"=== AEROLINEA: {self.nombre} (IATA: {self.codigo_iata}) ===")
        print("\n--- BASES Y AVIONES ---")
        for base in self.bases_aereas:
            print(f"Base: {base.nombre} (Hangares: {base.numero_hangares})")
            for av in base.aviones:
                print(f"  -> Avion: {av.numero_matricula} | Modelo: {av.modelo}")

    # d) Metodo para retornar tripulantes elegibles por base
    def obtener_tripulantes_elegibles_por_base(self, nombre_base, lista_tripulantes):
        return [t for t in lista_tripulantes if t.base_aerea.nombre.lower() == nombre_base.lower() and t.es_elegible_ascenso()]

    # e) Metodo para obtener reservaciones de un pasajero ordenadas por fecha
    def obtener_reservaciones_por_pasajero(self, numero_pasaporte):
        try:
            pasajero = next((p for p in self.pasajeros if p.numero_pasaporte == numero_pasaporte), None)
            if not pasajero:
                raise ErrorReservacion(f"Pasajero con pasaporte {numero_pasaporte} no encontrado.")
            
            reservaciones_ordenadas = sorted(pasajero.reservaciones, key=lambda r: r.fecha)
            return [{
                "fecha": r.fecha.strftime("%Y-%m-%d"),
                "asiento": r.numero_asiento,
                "precio": r.precio_boleto,
                "tripulante": r.tripulante.nombre
            } for r in reservaciones_ordenadas]
        except ErrorReservacion as e:
            print(f"Excepcion: {e}")
            return []