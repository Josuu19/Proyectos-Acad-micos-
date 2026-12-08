from artista import Artista

class Actor(Artista):
    def __init__(self, nombre: str, id_artista: str, anos_trayectoria: int, funciones_cartelera: int, rol_principal: str):
        super().__init__(nombre, id_artista, anos_trayectoria)
        self.funciones_cartelera = funciones_cartelera
        self.rol_principal = rol_principal

    def es_seleccionado_festival(self) -> bool:
        # Regla: > 20 funciones Y rol "Protagonista"
        return self.funciones_cartelera > 20 and self.rol_principal.strip().lower() == "protagonista"

    def obtener_informacion(self) -> str:
        seleccionado = "SI" if self.es_seleccionado_festival() else "NO"
        return (f"[Actor] ID: {self.id} | Nombre: {self.nombre} | "
                f"Trayectoria: {self.anos_trayectoria} años | Funciones: {self.funciones_cartelera} | "
                f"Rol: {self.rol_principal} | ¿Festival Internacional?: {seleccionado}")