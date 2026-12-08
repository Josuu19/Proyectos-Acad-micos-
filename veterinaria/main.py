"""
main.py
-------
Programa principal - Veterinaria.
Registra mascotas, las lista, calcula lo recaudado por especie Gato
y valida codigos duplicados.
"""

from mascota import Mascota
from lista_mascotas import ListaMascotas


def main():
    # b. Creamos la lista de mascotas y registramos al menos 6 mascotas,
    #    3 de especie "Perro" y 3 de especie "Gato", cubriendo los 4 niveles de membresia
    lista = ListaMascotas()

    mascotas_iniciales = [
        Mascota("M001", "Rocky", "Perro", "Labrador", 3, "Juan Perez", 120.00, "Platino"),
        Mascota("M002", "Firulais", "Perro", "Bulldog", 5, "Maria Gomez", 100.00, "Gold"),
        Mascota("M003", "Max", "Perro", "Pastor Aleman", 2, "Carlos Ruiz", 90.00, "Silver"),
        Mascota("M004", "Michi", "Gato", "Siames", 1, "Lucia Torres", 80.00, "Basico"),
        Mascota("M005", "Luna", "Gato", "Persa", 4, "Pedro Salas", 110.00, "Platino"),
        Mascota("M006", "Nala", "Gato", "Criollo", 2, "Ana Castro", 70.00, "Gold"),
    ]

    for m in mascotas_iniciales:
        lista.agregar_mascota(m)

    # c. Listar todas las mascotas registradas con todos sus atributos y costo final
    lista.listar_mascotas()

    # d. Obtener el monto total que la veterinaria recauda por todas las mascotas de especie Gato
    total_gatos = lista.total_recaudado_por_especie("Gato")
    print(f"\n Total recaudado por mascotas de especie Gato: S/ {total_gatos:.2f}")

    # e. Validacion: no permitir registrar una mascota cuyo codigo ya esta registrado
    print("\n===== PRUEBA DE VALIDACION DE CODIGO DUPLICADO =====")
    mascota_repetida = Mascota("M001", "Otro Nombre", "Perro", "Otra raza",
                                4, "Otro Duenio", 95.00, "Silver")
    lista.agregar_mascota(mascota_repetida)  # Debe rechazarse porque el codigo ya existe


if __name__ == "__main__":
    main()