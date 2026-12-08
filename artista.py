from abc import ABC, abstractmethod

class Artista(ABC):
    """
    Clase Abstracta: No se puede instanciar directamente.
    Servira como plantilla para Actor y Tecnico Escenico.
    """
    def __init__(self, nombre: str, id_artista: str, anos_trayectoria: int):
        self.nombre = nombre
        self.id = id_artista
        self.anos_trayectoria = anos_trayectoria

    @property
    def get_nombre(self) -> str:
        return self.nombre

    @abstractmethod
    def es_seleccionado_festival(self) -> bool:
        """Metodo abstracto a implementar en subclases."""
        pass

    @abstractmethod
    def obtener_informacion(self) -> str:
        """Metodo abstracto a implementar en subclases."""
        pass