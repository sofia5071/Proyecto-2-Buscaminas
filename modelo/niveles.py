from abc import ABC, abstractmethod

class NivelDificultad(ABC):
    @abstractmethod
    def obtener_configuracion(self) -> tuple[int, int, int]:
        pass

class Facil(NivelDificultad):
    def obtener_configuracion(self) -> tuple[int, int, int]:
        return (9, 9, 10)
        
class Medio(NivelDificultad):
    def obtener_configuracion(self) -> tuple[int, int, int]:
        return (16, 16, 40)
        
class Dificil(NivelDificultad):
    def obtener_configuracion(self) -> tuple[int, int, int]:
        return (16, 30, 99)