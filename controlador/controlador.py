from modelo.tablero import EstadoJuego
from modelo.niveles import Facil, Medio, Dificil

Niveles ={
    "facil" : Facil,
    "medio" : Medio,
    "dificil" : Dificil,
}

class ControladorBuscaminas:
    def __init__(self, modelo, vista, root, nivel = Facil()):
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
        clase_nivel = Niveles.get(nombre_nivel_dificultad, Facil)
        self.nivel = clase_nivel()
        self.iniciar_juego()

    def iniciar_juego(self):
        filas, columnas, minas = self.nivel.obtener_configuracion()
        self.detener_temporizador()
        self.segundos = 0
        self.temporizador_iniciado = False

        self.modelo.reiniciar(filas, columnas, minas)
        self.vista.construir_tablero(filas, columnas)
        self.vista.actualizar_temporizador(self.segundos)
        self.actualizar_tablero()

    def activar_temporizador(self):
        if not self.temporizador_iniciado and self.modelo.estado == EstadoJuego.JUGANDO:
            self.temporizador_iniciado = True
            self.iniciar_temporizador()

    def manejar_click_izquierdo(self, fila, columna):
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
        if self.modelo.estado != EstadoJuego.JUGANDO:
            return
        
        self.activar_temporizador()
        self.modelo.alternar_bandera(fila, columna)
        self.actualizar_tablero()

    def actualizar_tablero(self):
        for f in range(self.modelo.filas):
            for c in range(self.modelo.columnas):
                celda = self.modelo.cuadricula[f][c]
                estado_visual = self.mapear_estado_visual(celda)
                self.vista.actualizar_celda(f, c, estado_visual)

    def mapear_estado_visual(self, celda):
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
        if self.modelo.estado != EstadoJuego.JUGANDO:
            return
        self.segundos += 1
        self.vista.actualizar_temporizador(self.segundos)
        self.timer_id = self.root.after(1000, self.iniciar_temporizador)
        

    def detener_temporizador(self):
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
