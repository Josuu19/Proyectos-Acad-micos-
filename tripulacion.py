from abc import ABC, abstractmethod

from excepciones import ErrorAscenso

class Tripulante(ABC):
    def __init__(self, nombre, numero_empleado, horas_vuelo, base_aerea):
        self.nombre = nombre
        self.numero_empleado = numero_empleado
        self.horas_vuelo = horas_vuelo
        self.base_aerea = base_aerea  # Relacion: exacto una base aerea

    @abstractmethod
    def es_elegible_ascenso(self):
        pass

    @abstractmethod
    def obtener_info(self):
        pass

class Piloto(Tripulante):
    def __init__(self, nombre, numero_empleado, horas_vuelo, base_aerea, licencia_piloto, tipo_aeronave):
        super().__init__(nombre, numero_empleado, horas_vuelo, base_aerea)
        self.licencia_piloto = licencia_piloto
        self.tipo_aeronave = tipo_aeronave

    def es_elegible_ascenso(self):
        try:
            if self.horas_vuelo < 0:
                raise ErrorAscenso("Las horas de vuelo no pueden ser negativas.")
            return self.horas_vuelo > 3000
        except ErrorAscenso as e:
            print(f"Error controlado en piloto: {e}")
            return False

    def obtener_info(self):
        elegible = "Si" if self.es_elegible_ascenso() else "No"
        return f"Piloto: {self.nombre} | Licencia: {self.licencia_piloto} | Elegible Ascenso: {elegible}"

class Sobrecargo(Tripulante):
    def __init__(self, nombre, numero_empleado, horas_vuelo, base_aerea, idiomas, anos_servicio):
        super().__init__(nombre, numero_empleado, horas_vuelo, base_aerea)
        self.idiomas = idiomas
        self.anos_servicio = anos_servicio

    def es_elegible_ascenso(self):
        try:
            if self.anos_servicio < 0:
                raise ErrorAscenso("Los años de servicio no pueden ser negativos.")
            return self.anos_servicio > 5 and len(self.idiomas) >= 2
        except ErrorAscenso as e:
            print(f"Error controlado en sobrecargo: {e}")
            return False

    def obtener_info(self):
        elegible = "Si" if self.es_elegible_ascenso() else "No"
        return f"Sobrecargo: {self.nombre} | Años Servicio: {self.anos_servicio} | Elegible Ascenso: {elegible}"