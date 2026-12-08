"""
cliente.py
----------
Clase que representa a un Cliente del restaurante "Sabor Criollo".
"""

# Diccionario con los bonos de cortesia segun el nivel de fidelidad
BONOS_POR_NIVEL = {
    "A": 80,
    "B": 60,
    "C": 45,
    "D": 25,
    "E": 0
}


class Cliente:
    def __init__(self, dni, nombre_completo, direccion, distrito,
                 tipo_servicio, consumo_base, nivel_fidelidad):
        self.dni = dni
        self.nombre_completo = nombre_completo
        self.direccion = direccion
        self.distrito = distrito
        self.tipo_servicio = tipo_servicio          # "Delivery" o "En Local"
        self.consumo_base = consumo_base
        self.nivel_fidelidad = nivel_fidelidad.upper()  # A, B, C, D o E

    def obtener_bono(self):
        """Devuelve el bono de cortesia segun el nivel de fidelidad."""
        return BONOS_POR_NIVEL.get(self.nivel_fidelidad, 0)

    def calcular_monto_final(self):
        """Monto final = Consumo base + Bono (el bono no descuenta, se suma como cortesia)."""
        return self.consumo_base + self.obtener_bono()

    def __str__(self):
        return (
            f"DNI: {self.dni} | Nombre: {self.nombre_completo} | "
            f"Dirección: {self.direccion} | Distrito: {self.distrito} | "
            f"Tipo de servicio: {self.tipo_servicio} | "
            f"Consumo base: S/ {self.consumo_base:.2f} | "
            f"Nivel de fidelidad: {self.nivel_fidelidad} | "
            f"Bono: S/ {self.obtener_bono():.2f} | "
            f"Monto final: S/ {self.calcular_monto_final():.2f}"
        )
    