from modelo.tablero import EstadoJuego
from modelo.fabricaT import FabricaTablero
from modelo.niveles import Facil

class ControladorBuscaminas:
    """Conecta a el modelo del juego con la vista, así como encargarse de el temporizador
    
    Atributos:
        modelo (Tablero): Instancia del motor del juego
        vista (vistaBuscaminas): Interfaz gráfica
        root (tk.Tk): Ventana raíz de Tkinter usada para el temporizador
        nivel (NivelDificultad): Configuración de dificultad del juego
        segundos (int): Tiempo transcurrido de la partida actual en segundos
        timer_id (str | None): Identificador del temporizador programado con `after`
        temporizador_iniciado (bool): Indica si el cronómetro ya arrancó en la partida actual
    """
    def __init__(self, modelo, vista, root, nivel = Facil()):
        """Configura el controlador y registra los callbacks de la vista

        Args:
            modelo (Tablero): Modelo del juego
            vista (VistaBuscaminas): Interfaz gráfica
            root (tk.Tk): Ventana principal de Tkinter
            nivel (NivelDificultad, optional): Nivel inicial. Por defecto `Facil()`
        """
        self.modelo = modelo
        self.vista = vista
        self.root = root
        self.nivel = nivel

        self.segundos = 0
        self.timer_id = None
        self.temporizador_iniciado = False

        self.vista.set_callbacks(
            on_izquierdo = self.manejar_click_izquierdo,
            on_derecho = self.manejar_click_derecho,
            on_nuevo = self.iniciar_juego,
            on_dificultad = self.cambiar_dificultad,
        )

    def cambiar_dificultad(self, nombre_nivel_dificultad):
        """Cambia el nivel de dificultad actual creando un nuevo tablero y nivel mediante la
           fábrica e inicia una nueva partida
        
        Args:
            nombre_nivel_dificultad (str): Clave del nivel (`"facil"`, `"medio"` o `"dificil"`)
        """
        nuevo_modelo, nuevo_nivel = FabricaTablero.crear_por_nombre(nombre_nivel_dificultad)
        self.modelo = nuevo_modelo
        self.nivel = nuevo_nivel
        self.iniciar_juego()

    def iniciar_juego(self):
        """Reinicia el modelo, el temporizador y reconstruye el tablero en la vista"""
        filas, columnas, minas = self.nivel.obtener_configuracion()
        self.detener_temporizador()
        self.segundos = 0
        self.temporizador_iniciado = False

        self.modelo.reiniciar(filas, columnas, minas)
        self.vista.construir_tablero(filas, columnas)
        self.vista.actualizar_temporizador(self.segundos)
        self.actualizar_tablero()

    def activar_temporizador(self):
        """Incia el temporizador en la primera jugada válida de la partida"""
        if not self.temporizador_iniciado and self.modelo.estado == EstadoJuego.JUGANDO:
            self.temporizador_iniciado = True
            self.iniciar_temporizador()

    def manejar_click_izquierdo(self, fila, columna):
        """Procesa el descubrimiento de una casilla y gestiona el fin de partida
        
        Args:
            fila (int): Índice de la fila de la casilla pulsada
            columna (int): Índice de la columna de la casilla pulsada
        """
        if self.modelo.estado != EstadoJuego.JUGANDO:
            return

        self.activar_temporizador()
        estado = self.modelo.descubrir_celda(fila, columna)
        self.actualizar_tablero()

        if estado != EstadoJuego.JUGANDO:
            self.detener_temporizador()
            self.vista.bloquear_tablero()
            self.vista.mostrar_mensaje_fin(estado == EstadoJuego.GANADO)

    def manejar_click_derecho(self, fila, columna):
        """Procesa la colocación o el retiro de una bandera en una casilla
        
        Args:
            fila (int): Índice de la fila de la casilla pulsada
            columna (int): Índice de la columna de la casilla pulsada
        """
        if self.modelo.estado != EstadoJuego.JUGANDO:
            return
        
        self.activar_temporizador()
        self.modelo.alternar_bandera(fila, columna)
        self.actualizar_tablero()

    def actualizar_tablero(self):
        """Sincroniza el estado de cada celda del modelo con su equivalente en la vista"""
        for f in range(self.modelo.filas):
            for c in range(self.modelo.columnas):
                celda = self.modelo.cuadricula[f][c]
                estado_visual = self.mapear_estado_visual(celda)
                self.vista.actualizar_celda(f, c, estado_visual)

    def mapear_estado_visual(self, celda):
        """Traduce el estado interno de una ``Celda a un identificador visual para la vista
        
        Args:
            celda (Celda): Celda del modelo a interpretar

        Returns:
            str | int: `"mina"`, `"vacia"`, `"bandera"`, `"cubierta"` o el número
            de minas adyacentes (`1` a `8`) 
        """
        if celda.esta_descubierta:
            if celda.tiene_mina:
                return "mina"
            if celda.minas_adyacentes == 0:
                return "vacia"
            return celda.minas_adyacentes
        
        if celda.tiene_bandera:
            return "bandera"
        
        return "cubierta"
    
    def iniciar_temporizador(self):
        """Incrementa el contador cada segundo mientras la partida siga en juego"""
        if self.modelo.estado != EstadoJuego.JUGANDO:
            return
        self.segundos += 1
        self.vista.actualizar_temporizador(self.segundos)
        self.timer_id = self.root.after(1000, self.iniciar_temporizador)
        

    def detener_temporizador(self):
        """Cancela el ciclo programado del temporizador si está activo"""
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
