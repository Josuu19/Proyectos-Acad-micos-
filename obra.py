from typing import List
from artista import Artista

class Obra:
    def __init__(self, codigo: str, nombre: str, genero_teatral: str):
        self.codigo = codigo
        self.nombre = nombre
        self.genero_teatral = genero_teatral
        self.artistas: List[Artista] = []  # Inicialmente puede no tener artistas asignados

    def agregar_artista(self, artista: Artista):
        if isinstance(artista, Artista):
            self.artistas.append(artista)

    @property
    def get_nombre(self) -> str:
        return self.nombre

    @property
    def get_codigo(self) -> str:
        return self.codigo