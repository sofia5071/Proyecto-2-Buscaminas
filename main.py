import tkinter as tk
from controlador.controlador import ControladorBuscaminas
from modelo.tablero import Tablero
from vista.vista import VistaBuscaminas

def main():
    root = tk.Tk()
    root.title("Buscaminas")

    modelo = Tablero(filas = 9, columnas = 9, minas = 10)
    vista = VistaBuscaminas(root)
    controlador = ControladorBuscaminas(modelo, vista, root)
    controlador.iniciar_juego()
    root.mainloop()

if __name__ == "__main__":
    main()