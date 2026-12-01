from abc import ABC, abstractmethod

class NivelDificultad(ABC):
    """Interfaz abstracta para definir la configuración del tablero dependiendo de la dificultad elegida"""
    @abstractmethod
    def obtener_configuracion(self) -> tuple[int, int, int]:
        """Devuelve el número de filas columnas y minas del nivel

        Returns:
            tuple[int, int, int]: Tupla que indica `(filaas, columnas, minas)`
        """
        pass

class Facil(NivelDificultad):
    """Configuración del nivel Fácil (9x9 con 10 minas)"""
    def obtener_configuracion(self) -> tuple[int, int, int]:
        """Devuelve la configuracuón del nivel Fácil
        
        Returns:
            tuple[int, int, int]: `(9, 9, 10)`
        """
        return (9, 9, 10)
        
class Medio(NivelDificultad):
    """Configuración del nivel Medio (16x16 con 40 minas)"""
    def obtener_configuracion(self) -> tuple[int, int, int]:
        """Devuelve la configuracuón del nivel Medio
        
        Returns:
            tuple[int, int, int]: `(16, 16, 40)`
        """
        return (16, 16, 40)
        
class Dificil(NivelDificultad):
    """Configuración del nivel Difícil (16x30 con 99 minas)"""
    def obtener_configuracion(self) -> tuple[int, int, int]:
        """Devuelve la configuracuón del nivel Difícil
        
        Returns:
            tuple[int, int, int]: `(16, 30, 99)`
        """
        return (16, 30, 99)