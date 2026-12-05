from abc import ABC, abstractmethod
from itertools import product
import random

class EstrategiaColocacionMinas(ABC):
    """Interfaz para estrategias de colocación de minas en el tablero."""

    @abstractmethod
    def obtener_coordenadas(
        self, filas: int, columnas: int, minas: int
    ) -> list[tuple[int, int]]:
        """Devuelve una lista de coordenadas `(fila, columna)` donde colocar minas."""


class ColocacionAleatoria(EstrategiaColocacionMinas):
    """Distribuye las minas de forma aleatoria entre las casillas del tablero."""

    def obtener_coordenadas(
        self, filas: int, columnas: int, minas: int
    ) -> list[tuple[int, int]]:
        todas = list(product(range(filas), range(columnas)))
        return random.sample(todas, minas)


class ColocacionFija(EstrategiaColocacionMinas):
    """Coloca las minas en coordenadas exactas."""

    def __init__(self, coordenadas: list[tuple[int, int]]):
        self.coordenadas = list(coordenadas)

    def obtener_coordenadas(
        self, filas: int, columnas: int, minas: int
    ) -> list[tuple[int, int]]:
        validas: list[tuple[int, int]] = []
        vistas: set[tuple[int, int]] = set()

        for f, c in self.coordenadas:
            if 0 <= f < filas and 0 <= c < columnas and (f, c) not in vistas:
                vistas.add((f, c))
                validas.append((f, c))

        if minas is not None:
            return validas[:minas]
        return validas