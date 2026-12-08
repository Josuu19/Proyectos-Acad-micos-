from artista import Artista

class TecnicoEscenico(Artista):
    def __init__(self, nombre: str, id_artista: str, anos_trayectoria: int, especialidad_tecnica: str, montajes_realizados: int):
        super().__init__(nombre, id_artista, anos_trayectoria)
        self.especialidad_tecnica = especialidad_tecnica
        self.montajes_realizados = montajes_realizados

    def es_seleccionado_festival(self) -> bool:
        # Regla: Especialidad "Iluminación" o "Sonido" Y > 10 montajes
        especialidad = self.especialidad_tecnica.strip().lower()
        especialidad_valida = especialidad in ["iluminacion", "iluminacion", "sonido"]
        return especialidad_valida and self.montajes_realizados > 10

    def obtener_informacion(self) -> str:
        seleccionado = "SI" if self.es_seleccionado_festival() else "NO"
        return (f"[Tecnico] ID: {self.id} | Nombre: {self.nombre} | "
                f"Trayectoria: {self.anos_trayectoria} años | Especialidad: {self.especialidad_tecnica} | "
                f"Montajes: {self.montajes_realizados} | ¿Festival Internacional?: {seleccionado}")