from compania_teatral import CompaniaTeatral
from obra import Obra
from actor import Actor
from tecnico_escenico import TecnicoEscenico

def main():
    # 1. Crear 1 compañia teatral
    compania = CompaniaTeatral("COMP-001", "Teatro Nacional de Arte", "Peru")

    # 2. Crear 2 obras
    obra1 = Obra("OB-101", "Hamlet", "Tragedia")
    obra2 = Obra("OB-102", "El Fantasma de la Opera", "Musical")

    # 3. Crear Artistas para Obra 1 (1 Actor, 1 Tecnico)
    actor1 = Actor("Carlos Alcantara", "A-01", 15, 25, "Protagonista")  # Seleccionado
    tecnico1 = TecnicoEscenico("Lucia Mendez", "T-01", 8, "Iluminacion", 12)  # Seleccionado

    obra1.agregar_artista(actor1)
    obra1.agregar_artista(tecnico1)

    # 4. Crear Artistas para Obra 2 (1 Actor, 1 Tecnico)
    actor2 = Actor("Gisela Ponce", "A-02", 5, 10, "Secundario")  # No seleccionado
    tecnico2 = TecnicoEscenico("Roberto Gomez", "T-02", 12, "Vestuario", 15)  # No seleccionado

    obra2.agregar_artista(actor2)
    obra2.agregar_artista(tecnico2)

    # 5. Agregar las obras a la compañia
    compania.agregar_obra(obra1)
    compania.agregar_obra(obra2)

    # 6. Listar la informacion aplicando Polimorfismo
    compania.listar_informacion_completa()

if __name__ == "__main__":
    main()