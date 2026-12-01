import random
from enum import Enum
from .celda import Celda
from itertools import product

class EstadoJuego(Enum):
    """Representa los estados de una partida de el juego"""
    JUGANDO = "jugando"
    GANADO = "ganado"
    PERDIDO = "perdido"


class Tablero:
    """Motor del juego que se encarga de manejar la cuadrícula, minas, expansión y reglas del juego
    
    Atributos:
        filas (int): Número de filas del tablero
        columnas (int): Número de columnas del tablero
        minas (int): Cantidad total de minas en la partida
        estado (EstadoJuego): Estado actual de la partida
        cuadricula (list[list[Celda]]): Matriz bidimensional de objetos `Celda`
    """

    def __init__(self, filas, columnas, minas):
        """Incializa y construye un tablero con las filas, columnas y minas indicadas
        
        Args:
            filas (int): Cantidad de filas
            columnas (int): Cantidad de columnas
            minas(int): Cantidad de minas a distribuir en el tablero
        """
        self.filas = filas
        self.columnas = columnas
        self.minas = minas
        self.estado = EstadoJuego.JUGANDO
        self.cuadricula: list[list[Celda]] = [] 
        self.reiniciar(filas, columnas, minas)

    def reiniciar(self, filas, columnas, minas):
        """Reinicia la partida, distribuye las minas al azar en el tablero y calcula minas adyacentes
        
        Args:
            filas (int): Nuevo número de filas
            columnas (int): Nuevo número de columnas
            minas (int): Cantidad de minas a distribuir en el tablero
        """
        self.filas = filas
        self.columnas = columnas
        self.minas = minas
        self.estado = EstadoJuego.JUGANDO
        self.cuadricula = [[Celda(False) for _ in range(self.columnas)] for _ in range(self.filas)]
        
        coordenadas_minas = random.sample(list(product(range(self.filas), range(self.columnas))), self.minas)

        for f, c in coordenadas_minas:
            self.cuadricula[f][c].tiene_mina = True

        for f in range(self.filas):
            for c in range(self.columnas):
                if not self.cuadricula[f][c].tiene_mina:
                        self.contar_minas_adyacentes(f, c) 
        

    def contar_minas_adyacentes(self, fila, columna):
        """Calcula y almacena cuántas minas rodean a una casilla específica
        
        Args:
            fila (int): Índice de fila de la casilla deseada
            columna (int): Índice de columna de la casilla deseada
        """
        for df in range(fila-1, fila+2):
            for dc in range(columna-1, columna+2):
                if ((df==fila and dc==columna) or not self.dentro_tablero(df, dc)): 
                    continue
                if self.cuadricula[df][dc].tiene_mina: 
                    self.cuadricula[fila][columna].minas_adyacentes += 1


    def dentro_tablero(self, fila, columna):
        """Verifica si una coordenada de casilla está dentro de los límites del tablero
        
        Args:
            fila (int): Índice de la fila de la casilla a verificar
            columna (int): Índice de la columna de la casilla a verificar
        
        Returns:
            bool: `True` si la posición es válida, `False` en caso contrario
        """
        return 0 <= fila < self.filas and 0 <= columna < self.columnas
    
    def descubrir_celda(self, fila, columna):
        """Descubre una casilla, aplica expansión automática si es vacía y evalúa el fin del juego
        
        Ignora casillas ya descubiertas o marcadas con bandera, así como clicks fuera de una partida activa.
        Si la casilla tiene mina, marca derrota y revela todas las minas; si todas las casillas están descubiertas, 
        marca victoria.

        Args:
            fila(int): Índice de fila de la casilla a descubrir
            columna (int): Índice de columna de la casilla a descubrir

        Returns:
            EstadoJuego: Estado actualizado de la partida tras la jugada
        """
        if self.estado != EstadoJuego.JUGANDO:
            return self.estado

        celda = self.cuadricula[fila][columna]

        if celda.esta_descubierta or celda.tiene_bandera:
            return self.estado

        celda.esta_descubierta = True

        if celda.tiene_mina:
            self.estado = EstadoJuego.PERDIDO
            self.revelar_minas()
            return self.estado

        if (celda.minas_adyacentes == 0):
            stack = [(fila,columna)]

            while len(stack)>0:
                f, c = stack[-1]
                stack.pop()
                
                for df in range(f-1, f+2):
                    for dc in range(c-1, c+2):
                        if ((df==f and dc==c) or not self.dentro_tablero(df, dc)): 
                            continue
                        siguiente = self.cuadricula[df][dc]
                        if not siguiente.esta_descubierta and not siguiente.tiene_mina and not siguiente.tiene_bandera:
                            siguiente.esta_descubierta = True
                            if siguiente.minas_adyacentes == 0:
                                stack.append((df, dc))
        
        if self.todas_celdas_seguras_descubiertas():
            self.estado = EstadoJuego.GANADO

        return self.estado

    def alternar_bandera(self, fila, columna):
        """Coloca o quita una bandera en una casilla cubierta si el juego está activo
        
        Args:
            fila (int): Índice de fila de la casilla
            columna (int): Índice de columna de la casilla
        """
        if (self.estado != EstadoJuego.JUGANDO):
            return
        celda = self.cuadricula[fila][columna]
        if not celda.esta_descubierta:
            celda.tiene_bandera = not celda.tiene_bandera
                                
    def todas_celdas_seguras_descubiertas(self):
        """Comprueba su ya se descubrieron todas las casillas sin mina
        
        Returns:
            bool: `True` si no quedad casillas seguras por descubrir, `False` en otro caso
        """
        for fila in self.cuadricula:
            for celda in fila:
                if not celda.tiene_mina and not celda.esta_descubierta:
                    return False
        return True

    def revelar_minas(self):
        """Marca como descubiertas todas las casillas que contienen mina"""
        for fila in self.cuadricula:
            for celda in fila:
                if celda.tiene_mina:
                    celda.esta_descubierta = True            
        