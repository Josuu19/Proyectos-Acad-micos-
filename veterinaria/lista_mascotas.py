"""
lista_mascotas.py
------------------
Clase que gestiona la lista de mascotas registradas en la veterinaria.
"""

from mascota import Mascota


class ListaMascotas:
    def __init__(self):
        self.mascotas = []  # Lista que almacenará objetos Mascota

    def existe_codigo(self, codigo):
        """Valida si un código de mascota ya fue registrado previamente."""
        for mascota in self.mascotas:
            if mascota.codigo == codigo:
                return True
        return False

    def agregar_mascota(self, mascota: Mascota):
        """
        Agrega una mascota a la lista, siempre y cuando su código
        no esté previamente registrado.
        """
        if self.existe_codigo(mascota.codigo):
            print(f" No se pudo registrar: el código {mascota.codigo} ya existe en el sistema.")
            return False
        else:
            self.mascotas.append(mascota)
            print(f" Mascota con código {mascota.codigo} registrada correctamente.")
            return True

    def listar_mascotas(self):
        """Muestra todas las mascotas registradas con todos sus atributos y su costo final."""
        print("\n===== LISTADO DE MASCOTAS REGISTRADAS =====")
        if not self.mascotas:
            print("No hay mascotas registradas.")
            return
        for i, mascota in enumerate(self.mascotas, start=1):
            print(f"\nMascota #{i}")
            print(mascota)

    def total_recaudado_por_especie(self, especie):
        """Calcula el monto total recaudado por las mascotas de una especie dada."""
        total = 0
        for mascota in self.mascotas:
            if mascota.especie.strip().lower() == especie.strip().lower():
                total += mascota.calcular_costo_final()
        return total