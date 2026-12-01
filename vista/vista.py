import tkinter as tk
from tkinter import ttk, messagebox

class VistaBuscaminas:
    """Interfaz gráfica en Tkinter para visualizar el tablero y capturar eventos del usuario
    
    Atributos:
        root (tk.Tk): Ventana principal de la aplicación
        style (ttk.Style): Gestiona los estilos para ``ttk
        botones (list[list[tk.Button]]): Matriz bidimensional de botones que representa el tablero
        callback_izquierdo: Función llamada al hacer click izquierdo en `(fila, columna)`
        callback_derecho: Función llamada al hacer click derecho en `(fila, columna)`
        callback_nuevo: Función llamada al pulsar el botón de nuevo juego
        callback_dificultad: Función llamada al seleccionar un nivel de dificultad
    """
    def __init__(self, root):
        """Construye los contenedores principales, controles superiores y el tablero visualmente
        
        Args:
            root (tk.Tk): Ventana raíz de Tkinter
        """
        self.root = root
        self.root.title("Buscaminas - Proyecto MVC")
        self.root.configure(bg="#f0f0f0")
        
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.botones = []
        self.callback_izquierdo = None
        self.callback_derecho = None
        self.callback_nuevo = None
        self.callback_dificultad = None

        # --- Controles superiores ---
        self.frame_top = tk.Frame(root, bg="#f0f0f0")
        self.frame_top.pack(pady=10)

        self.btn_nuevo = ttk.Button(self.frame_top, text="Nuevo Juego", command=self._on_nuevo)
        self.btn_nuevo.pack(side=tk.LEFT, padx=10)

        for texto, clave in [("Fácil", "facil"), ("Medio", "medio"), ("Difícil", "dificil")]:
            btn_dif = ttk.Button(self.frame_top, text = texto, command = lambda n = clave : self._seleccionar_dificultad(n),)
            btn_dif.pack(side=tk.LEFT, padx = 3)

        # Arreglamos el ancho del temporizador para que no se corte el texto
        self.label_tiempo = tk.Label(self.frame_top, text="Tiempo: 000", font=("Consolas", 14, "bold"), 
                                     bg="black", fg="red", width=12)
        self.label_tiempo.pack(side=tk.LEFT, padx=20)

        # --- Frame para el tablero ---
        self.frame_tablero = tk.Frame(root, bg="#a0a0a0", bd=3, relief="sunken")
        self.frame_tablero.pack(padx=15, pady=10)

    def set_callbacks(self, on_izquierdo, on_derecho, on_nuevo, on_dificultad = None):
        """Registra las funciones manejadoras de eventos del controlador
        
        Args:
            on_izquierdo (Callable[[int, int], None]): Callback del click izquierdo
            on_derecho (Callable[[int, int], None]): Callback del click derecho
            on_nuevo (Callable[[], None]): Callback para reiniciar la partida
            on_dificultad (Callable[[str], None]): Callback para cambiar dificultad
        """
        self.callback_izquierdo = on_izquierdo
        self.callback_derecho = on_derecho
        self.callback_nuevo = on_nuevo
        self.callback_dificultad = on_dificultad

    def _seleccionar_dificultad(self, nivel):
        """Notifica al controlador la selección de un nivel de dificultad
        
        Args:
            nivel (str): Identificador del nivel de dificultad seleccionada
        """
        if self.callback_dificultad:
            self.callback_dificultad(nivel)

    def _on_nuevo(self):
        """Notifica al controlador que se solicitó iniciar un juego nuevo"""
        if self.callback_nuevo:
            self.callback_nuevo()

    def construir_tablero(self, filas, columnas):
        """Crea la cuadrícula de botones según las dimensiones dadas
        
        Args:
            filas (int): Número de filas del tablero
            columnas (int): Número de columnas del tablero
        """
        for widget in self.frame_tablero.winfo_children():
            widget.destroy()
        self.botones = []

        for f in range(filas):
            fila_botones = []
            for c in range(columnas):
                # highlightthickness=0 quita el borde feo de selección
                # bd=1 y relief="solid" hace que se vean como cuadritos unidos
                btn = tk.Button(self.frame_tablero, text="", width=2, height=1, 
                                font=("Arial", 12, "bold"), bg="#d0d0d0", relief="solid", bd=1,
                                highlightthickness=0)
                
                btn.bind("<Button-1>", lambda e, f=f, c=c: self._clic_izq(f, c))
                btn.bind("<Button-3>", lambda e, f=f, c=c: self._clic_der(f, c))
                
                # padx=1 y pady=1 separa un micro-pixel para que se vean las líneas
                btn.grid(row=f, column=c, padx=1, pady=1)
                fila_botones.append(btn)
            self.botones.append(fila_botones)

    def _clic_izq(self, f, c):
        """Invoca el callback de click izquierdo para la casilla `(f, c)`
        
        Args:
            f (int): índice de fila de la casilla
            c (int): Índice de columna de la casilla
        """
        if self.callback_izquierdo:
            self.callback_izquierdo(f, c)

    def _clic_der(self, f, c):
        """Invoca el callback de click derecho para la casiila `(f,c)`
        
        Args:
            f (int): índice de fila de la casilla
            c (int): Índice de columna de la casilla
        """
        if self.callback_derecho:
            self.callback_derecho(f, c)

    def actualizar_celda(self, f, c, estado_visual):
        """Actualiza el aspecto visual de un botón de las casillas según su estado en el juego
        
        Args: 
            f (int): Índice de la fila del botón
            c (int): Índice de la columna del botón
            estado_visual (str | int): Estado de la casilla traducido a una string o un entero (`"cubierta"`, `"bandera"`, `"mina"`, `"vacia"` o un entero del `1`al `8`)
        """
        btn = self.botones[f][c]
        
        if estado_visual == "cubierta":
            btn.config(text="", bg="#d0d0d0", state="normal", relief="solid")
        
        elif estado_visual == "bandera":
            # F de Bandera, roja
            btn.config(text="F", fg="#FF0000", bg="#d0d0d0", state="normal", relief="solid")
        
        elif estado_visual == "mina":
            # Ahora es una X negra grande en fondo rojo claro
            btn.config(text="X", bg="#ff8888", state="disabled", relief="flat",
                       disabledforeground="#000000")
        
        elif estado_visual == "vacia":
            # Fondo blanco para casillas destapadas
            btn.config(text="", bg="#ffffff", state="disabled", relief="flat")
        
        elif isinstance(estado_visual, int): # Es un número
            btn.config(text=str(estado_visual), bg="#ffffff", state="disabled", relief="flat",
                       disabledforeground=self._color_numero(estado_visual))

    def _color_numero(self, n):
        """Devuelve el color del texto asociado a un número de minas adyacentes
        
        Args:
            n (int): Cantidad de minas adyacentes (`1` a `8`)

        Returns:
            str: Código hexadecimal del color para Tkinter
        """
        colores = {1: "#0000FF", 2: "#008000", 3: "#FF0000", 4: "#000080", 
                   5: "#800000", 6: "#008080", 7: "#000000", 8: "#808080"}
        return colores.get(n, "black")

    def actualizar_temporizador(self, segundos):
        """Actualiza la etiqueta del cronómetro en formato de tres dígitos
        
        Args:
            segundos (int): Segundos transcurridos en la partida
        """
        self.label_tiempo.config(text=f"Tiempo: {segundos:03d}")

    def bloquear_tablero(self):
        """Deshabilita todos los botones del tablero"""
        for fila in self.botones:
            for btn in fila:
                btn.config(state="disabled")

    def mostrar_mensaje_fin(self, ganar):
        """Muestra un cuadro de diálogo informativo al ganar o perder la partida
        
        Args:
            ganar (bool): `True` si el jugador ganó, `False` si perdió la partida
        """
        if ganar :
            messagebox.showinfo("Enhorabuena","¡Felicidades! Ganaste la partida :)")
        else:
            messagebox.showwarning("Fin del juego", "Pisaste una mina, perdiste :(")

# ==========================================
# BLOQUE DE PRUEBA
# ==========================================
if __name__ == "__main__":
    root = tk.Tk()
    vista = VistaBuscaminas(root)
    vista.construir_tablero(9, 9)
    
    # Llenamos una zona para probar cómo se ve el juego real
    vista.actualizar_celda(0, 0, 1)
    vista.actualizar_celda(0, 1, 2)
    vista.actualizar_celda(0, 2, 3)
    vista.actualizar_celda(0, 3, "vacia")
    vista.actualizar_celda(0, 4, "vacia")
    
    vista.actualizar_celda(1, 0, "bandera")
    vista.actualizar_celda(5, 5, "mina")
    
    vista.actualizar_temporizador(42)
    
    root.mainloop()
