import tkinter as tk
from controlador.controlador import ControladorBuscaminas
from modelo.fabricaT import FabricaTablero
from modelo.niveles import Facil
from vista.vista import VistaBuscaminas

def main():
    """Inicializa los componentes MVC y arranca el loop de la aplicación"""
    root = tk.Tk()
    root.title("Buscaminas")

    nivel_inicial = Facil()
    modelo = FabricaTablero.crear_por_nivel(nivel_inicial)
    vista = VistaBuscaminas(root)
    controlador = ControladorBuscaminas(modelo, vista, root, nivel_inicial)
    controlador.iniciar_juego()
    root.mainloop()

if __name__ == "__main__":
    main()