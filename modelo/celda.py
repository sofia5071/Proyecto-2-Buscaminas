class Celda:
    """Representa una celda individual dentro del tablero del Buscaminas.

    Atributos:
        tiene_mina (bool): Indica si la casilla contiene una mina
        tiene_bandera (bool): Indica si la casilla fue marcada con bandera
        esta_descubierta (bool): Indica si la casilla ya fue revelada
        minas_adyacentes (int): Indica cuántas minas hay en las casillas vecinas
    """
    def __init__(self, tiene_mina):
        """Inicializa una nueva celda no descubierta y sin bandera

        Args:
            tiene_mina (bool): Define si la celda inicia con una mina
        """
        self.tiene_mina = tiene_mina
        self.tiene_bandera = False
        self.esta_descubierta = False
        self.minas_adyacentes = 0
