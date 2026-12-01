from .niveles import Facil, Medio, Dificil, NivelDificultad
from .tablero import Tablero

class FabricaTablero:
    """Fábrica encargada de crear intancias de `Tablero`según el nivel de dificultad elegido
    
    Atributos de clase:
        Niveles (dict[str, type[NivelDificultad]]): Mapeo entre identificadores de dificultad y sus 
            clases de configuración correspondientes
    """

    Niveles ={
    "facil" : Facil,
    "medio" : Medio,
    "dificil" : Dificil,
    }

    @classmethod
    def crear_por_nivel(cls, nivel) -> Tablero:
        """Crea un `Tablero`a partir de un objeto de configuración de dificultad
        
        Args: 
            nivel (NivelDificultad): Instancia de nivel que define filas, columnas y minas del tablero

        Returns:
            Tablero: Nueva instancia de `Tablero`configurada para el nivel indicado
        """
        filas, columnas, minas = nivel.obtener_configuracion()
        return Tablero(filas, columnas, minas)

    @classmethod
    def crear_por_nombre(cls, nombre_nivel):
        """Crea un `Tablero` y su nivel correspondiente a partir del nombre del nivel.
        Si el nombre no existe en `Niveles`, utiliza `Facil` como predeterminado

        Args:
            nombre_nivel (str): Clave del nivel (`"facil"`, `"medio"` o `"dificil"`)

        Returns:
            tuple[Tablero, NivelDificultad]: Tupla con el nuevo `Tablero` y la
                instancia de `NivelDificultad` creada
        """
        clase_nivel = cls.Niveles.get(nombre_nivel, Facil)
        nivel = clase_nivel()
        return cls.crear_por_nivel(nivel), nivel