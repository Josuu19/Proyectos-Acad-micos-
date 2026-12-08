from typing import List
from obra import Obra

class CompaniaTeatral:
    def __init__(self, codigo: str, nombre: str, pais_origen: str):
        self.codigo = codigo
        self.nombre = nombre
        self.pais_origen = pais_origen
        self.obras: List[Obra] = []  # Inicialmente puede no tener obras

    def agregar_obra(self, obra: Obra):
        if isinstance(obra, Obra):
            self.obras.append(obra)

    def listar_informacion_completa(self):
        """Método solicitado en el item (c): Utiliza polimorfismo."""
        print("=" * 75)
        print("                 REPORTE DE COMPAÑIA TEATRAL                             ")
        print("=" * 75)
        print(f"Compañia: {self.nombre} (Codigo: {self.codigo})")
        print(f"Pais de Origen: {self.pais_origen}")
        print("-" * 75)

        if not self.obras:
            print("No hay obras registradas en la compañia.")
            return

        for obra in self.obras:
            print(f"\n  -> OBRA: {obra.get_nombre} [Codigo: {obra.get_codigo}]")
            print("     Elenco y Personal Tecnico:")

            if not obra.artistas:
                print("     (No hay artistas asignados a esta obra)")
            else:
                for artista in obra.artistas:
                    # Polimorfismo: llama a 'obtener_informacion()' segun el tipo de objeto
                    print(f"       * {artista.obtener_informacion()}")

        print("=" * 75 + "\n")