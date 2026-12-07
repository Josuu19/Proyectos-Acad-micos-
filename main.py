from aerolinea import Aerolinea, Avion, BaseAerea
from pasajero import Pasajero, Reservacion
from tripulacion import Piloto, Sobrecargo


if __name__ == "__main__":
    # Inicializacion
    aero = Aerolinea("Mexicana Global", "MXG")
    base1 = BaseAerea("Ciudad de Mexico", 5)
    base2 = BaseAerea("Cancun", 3)
    
    aero.agregar_base_aerea(base1)
    aero.agregar_base_aerea(base2)

    base1.agregar_avion(Avion("XA-ABC", "Boeing 737", 180))
    base2.agregar_avion(Avion("XA-XYZ", "Airbus A320", 150))

    piloto = Piloto("Carlos Perez", "P001", 3500, base1, "LIC-9988", "Boeing 737")
    sobrecargo = Sobrecargo("Ana Gomez", "S001", 1200, base1, ["Español", "Ingles"], 6)

    p1 = Pasajero("Luis Torres", "A1234567", "Mexicana")
    aero.registrar_pasajero(p1)

    # Creacion de reservaciones (Clase Asociación)
    res1 = Reservacion("12A", "2026-05-10", 250.0, piloto, p1)
    res2 = Reservacion("14B", "2026-03-01", 300.0, sobrecargo, p1)
    p1.agregar_reservacion(res1)
    p1.agregar_reservacion(res2)

    tripulantes = [piloto, sobrecargo]

    print("\n--- PRUEBA C (Polimorfismo) ---")
    for t in tripulantes:
        print(t.obtener_info())

    print("\n--- PRUEBA D (Elegibles en CDMX) ---")
    for t in aero.obtener_tripulantes_elegibles_por_base("Ciudad de Mexico", tripulantes):
        print(f"- {t.nombre} es elegible.")

    print("\n--- PRUEBA E (Reservaciones ordenadas) ---")
    for r in aero.obtener_reservaciones_por_pasajero("A1234567"):
        print(f"Fecha: {r['fecha']} | Asiento: {r['asiento']} | Operador: {r['tripulante']}")