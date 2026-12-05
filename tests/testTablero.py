import unittest
from modelo.celda import Celda
from modelo.tablero import EstadoJuego, Tablero
from modelo.fabricaT import FabricaTablero
from modelo.niveles import Dificil, Facil, Medio

class TestTablero(unittest.TestCase):
    """Pruebas unitarias para el motor del buscaminas"""
    def preparar_tablero_manual(self, filas, columnas, minas_coords) -> Tablero:
        """Crea un tablero manualmente con minas en posiciones específicas
        
        Args:
            filas (int): Número de filas del tablero
            columnas (int): Número de columnas del tablero
            minas_coords (list[tuple[int, int]]): Lista de coordenadas ``(fila, columna)``
                donde se colocarán minas

        Returns:
            Tablero: Instancia configurada con el estado de juego ``EstadoJuego.JUGANDO`` con 
                minas y adyacencias calculados
        """
        tablero = Tablero(filas = filas, columnas = columnas, minas = len(minas_coords))
        tablero.estado = EstadoJuego.JUGANDO
        tablero.cuadricula = [[Celda(False) for _ in range(columnas)] for _ in range(filas)]
        for f, c in minas_coords:
            tablero.cuadricula[f][c].tiene_mina = True
        
        for f in range (filas):
            for c in range (columnas):
                if not tablero.cuadricula[f][c].tiene_mina:
                    tablero.contar_minas_adyacentes(f, c)
        return tablero
    
    def test_contar_minas_adyacentes(self):
        """""Verifica el cálculo de minas vecinas en bordes, centro y esquinas"""
        tablero = self.preparar_tablero_manual(3, 3, [(0, 0), (1, 2)])

        self.assertEqual(tablero.cuadricula[0][1].minas_adyacentes, 2)
        self.assertEqual(tablero.cuadricula[1][1].minas_adyacentes, 2)
        self.assertEqual(tablero.cuadricula[2][2].minas_adyacentes, 1)
        self.assertEqual(tablero.cuadricula[2][0].minas_adyacentes, 0)

    def test_dentro_tablero(self):
        """Comprueba que ``dentro_tablero`` acepte límites válidos"""
        tablero = self.preparar_tablero_manual(3, 4, [])

        # Dentro de rango:
        self.assertTrue(tablero.dentro_tablero(0, 0))
        self.assertTrue(tablero.dentro_tablero(2, 3))

        # Fuera de rango: 
        self.assertFalse(tablero.dentro_tablero(-1, 0))
        self.assertFalse(tablero.dentro_tablero(0, -1))
        self.assertFalse(tablero.dentro_tablero(3, 0))
        self.assertFalse(tablero.dentro_tablero(0, 4))
    
    def test_descubrir_mina_causa_derrota(self):
        """Verifica que descubrir una mina cambie el estado a ``PERDIDO`` y revele las minas"""
        tablero = self.preparar_tablero_manual(3,3, [(0, 2), (2, 2)])
        estado = tablero.descubrir_celda(0, 2)
        self.assertEqual(estado, EstadoJuego.PERDIDO)
        self.assertTrue(tablero.cuadricula[0][2].esta_descubierta)
        self.assertTrue(tablero.cuadricula[2][2].esta_descubierta)

    def test_poner_y_quitar_bandera_se_permite_descubrir_casilla(self):
        """Comprueba que una bandera bloquea el descubrimiento de una celda o casilla hasta ser quitada"""
        tablero = self.preparar_tablero_manual(3, 3, [(2, 2)])

        # Colocamos una bandera e intentamos descubrir la casilla
        tablero.alternar_bandera(0,0)
        self.assertTrue(tablero.cuadricula[0][0].tiene_bandera)
        tablero.descubrir_celda(0, 0)
        self.assertFalse(tablero.cuadricula[0][0].esta_descubierta)

        # Quitamos la bandera e intentamos descubrir la casilla
        tablero.alternar_bandera(0, 0)
        self.assertFalse(tablero.cuadricula[0][0].tiene_bandera)
        tablero.descubrir_celda(0, 0)
        self.assertTrue(tablero.cuadricula[0][0].esta_descubierta)

    def test_expansion_en_casilla_vacia(self):
        """Valida la expansión automática en cascada hasta la frontera de casillas con adyacencias a minas"""
        tablero = self.preparar_tablero_manual(3, 4, [(0, 3), (2, 3)])
        tablero.descubrir_celda(1, 0)

        # Celdas vacías y fronteras descubiertas
        self.assertTrue(tablero.cuadricula[1][1].esta_descubierta)
        self.assertEqual(tablero.cuadricula[1][1].minas_adyacentes, 0)
        self.assertTrue(tablero.cuadricula[1][2].esta_descubierta)
        self.assertEqual(tablero.cuadricula[1][2].minas_adyacentes, 2)

        # Minas y celdas restantes sin descubrir mientras continúa la partida
        self.assertFalse(tablero.cuadricula[0][3].esta_descubierta)
        self.assertFalse(tablero.cuadricula[2][3].esta_descubierta)
        self.assertEqual(tablero.estado, EstadoJuego.JUGANDO)

    def test_ganar_sin_marcar_todas_las_minas(self):
         """Verifica la victoria al revelar todas las celdas seguras sin marcar banderas"""
         tablero = self.preparar_tablero_manual(2, 2, [(1, 1)])

         tablero.descubrir_celda(0, 0)
         tablero.descubrir_celda(0, 1)
         estado = tablero.descubrir_celda(1, 0)

         self.assertEqual(estado, EstadoJuego.GANADO)
         self.assertFalse(tablero.cuadricula[1][1].tiene_bandera)
         self.assertFalse(tablero.cuadricula[1][1].esta_descubierta)

    def test_no_se_puede_jugar_despues_de_terminar_partida(self):
        """Asegura que ``alternar_bandera`` no modifique celdas una vez perdida la partida"""
        tablero = self.preparar_tablero_manual(2, 2, [(0, 0)])
        tablero.descubrir_celda(0, 0)
        self.assertEqual(tablero.estado, EstadoJuego.PERDIDO)
        
        tablero.alternar_bandera(1, 1)
        self.assertFalse(tablero.cuadricula[1][1].tiene_bandera)

    def test_reiniciar_tablero(self):
        """Comprueba que ``reiniciar`` restablezca el estado y aplique dimensiones y minas"""
        tablero = self.preparar_tablero_manual(3, 3, [(0, 0)])
        tablero.descubrir_celda(0, 0)

        tablero.reiniciar(4, 4, 3)
        self.assertEqual(tablero.estado, EstadoJuego.JUGANDO)
        self.assertEqual((tablero.filas, tablero.columnas, tablero.minas), (4, 4, 3))
        minas_colocadas = sum(1 for fila in tablero.cuadricula for celda in fila if celda.tiene_mina)
        self.assertEqual(minas_colocadas, 3)

    def test_niveles_y_fabrica(self):
        """Valida las configuraciones de dificultad y la creación desde ``FabricaTablero``"""
        self.assertEqual(Facil().obtener_configuracion(), (9, 9, 10))
        self.assertEqual(Medio().obtener_configuracion(), (16, 16, 40))
        self.assertEqual(Dificil().obtener_configuracion(), (16, 30, 99))

        tablero_medio, nivel_medio = FabricaTablero.crear_por_nombre("medio")
        self.assertIsInstance(nivel_medio, Medio)
        self.assertEqual((tablero_medio.filas, tablero_medio.columnas, tablero_medio.minas), (16, 16, 40))

        _, nivel_deft = FabricaTablero.crear_por_nombre("otro")
        self.assertIsInstance(nivel_deft, Facil)

if __name__ == "__main__":
    unittest.main()