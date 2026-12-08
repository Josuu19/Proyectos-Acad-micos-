"""
mascota.py
----------
Clase que representa una Mascota registrada en la veterinaria.
"""

# Diccionario con los descuentos según el nivel de membresía
DESCUENTOS_POR_NIVEL = {
    "PLATINO": 80,
    "GOLD": 50,
    "SILVER": 30,
    "BASICO": 0
}


class Mascota:
    def __init__(self, codigo, nombre, especie, raza, edad,
                 nombre_dueno, costo_base, nivel_membresia):
        self.codigo = codigo
        self.nombre = nombre
        self.especie = especie              # "Perro" o "Gato"
        self.raza = raza
        self.edad = edad
        self.nombre_dueno = nombre_dueno
        self.costo_base = costo_base
        self.nivel_membresia = nivel_membresia.upper()  # PLATINO, GOLD, SILVER, BASICO

    def obtener_descuento(self):
        """Devuelve el descuento según el nivel de membresía."""
        return DESCUENTOS_POR_NIVEL.get(self.nivel_membresia, 0)

    def calcular_costo_final(self):
        """Costo final = Costo base - Descuento por membresía."""
        return self.costo_base - self.obtener_descuento()

    def __str__(self):
        return (
            f"Código: {self.codigo} | Nombre: {self.nombre} | "
            f"Especie: {self.especie} | Raza: {self.raza} | Edad: {self.edad} | "
            f"Dueño: {self.nombre_dueno} | Costo base: S/ {self.costo_base:.2f} | "
            f"Nivel de membresía: {self.nivel_membresia} | "
            f"Descuento: S/ {self.obtener_descuento():.2f} | "
            f"Costo final: S/ {self.calcular_costo_final():.2f}"
        )