import unittest
from modelo.estrategia_minas import ColocacionAleatoria, ColocacionFija
from modelo.fabricaT import FabricaTablero
from modelo.niveles import Dificil, Facil, Medio
from modelo.tablero import EstadoJuego, Tablero


class TestTablero(unittest.TestCase):
    """Pruebas unitarias para el motor del buscaminas."""

    def preparar_tablero_con_estrategia(self, filas, columnas, minas_coords):
        """Crea un tablero usando ``ColocacionFija`` con minas en posiciones específicas."""
        estrategia = ColocacionFija(minas_coords)
        return Tablero(filas, columnas, len(minas_coords), estrategia)

    def test_contar_minas_adyacentes(self):
        """Verifica el cálculo de minas vecinas en bordes, centro y esquinas."""
        tablero = self.preparar_tablero_con_estrategia(3, 3, [(0, 0), (1, 2)])

        self.assertEqual(tablero.cuadricula[0][1].minas_adyacentes, 2)
        self.assertEqual(tablero.cuadricula[1][1].minas_adyacentes, 2)
        self.assertEqual(tablero.cuadricula[2][2].minas_adyacentes, 1)
        self.assertEqual(tablero.cuadricula[2][0].minas_adyacentes, 0)

    def test_dentro_tablero(self):
        """Comprueba que ``dentro_tablero`` acepte límites válidos."""
        tablero = self.preparar_tablero_con_estrategia(3, 4, [])

        # Dentro de rango:
        self.assertTrue(tablero.dentro_tablero(0, 0))
        self.assertTrue(tablero.dentro_tablero(2, 3))

        # Fuera de rango:
        self.assertFalse(tablero.dentro_tablero(-1, 0))
        self.assertFalse(tablero.dentro_tablero(0, -1))
        self.assertFalse(tablero.dentro_tablero(3, 0))
        self.assertFalse(tablero.dentro_tablero(0, 4))

    def test_descubrir_mina_causa_derrota(self):
        """Verifica que descubrir una mina cambie el estado a ``PERDIDO`` y revele las minas."""
        tablero = self.preparar_tablero_con_estrategia(3, 3, [(0, 2), (2, 2)])
        estado = tablero.descubrir_celda(0, 2)
        self.assertEqual(estado, EstadoJuego.PERDIDO)
        self.assertTrue(tablero.cuadricula[0][2].esta_descubierta)
        self.assertTrue(tablero.cuadricula[2][2].esta_descubierta)

    def test_poner_y_quitar_bandera_se_permite_descubrir_casilla(self):
        """Comprueba que una bandera bloquea el descubrimiento de una celda hasta ser quitada."""
        tablero = self.preparar_tablero_con_estrategia(3, 3, [(2, 2)])

        # Colocamos una bandera e intentamos descubrir la casilla
        tablero.alternar_bandera(0, 0)
        self.assertTrue(tablero.cuadricula[0][0].tiene_bandera)
        tablero.descubrir_celda(0, 0)
        self.assertFalse(tablero.cuadricula[0][0].esta_descubierta)

        # Quitamos la bandera e intentamos descubrir la casilla
        tablero.alternar_bandera(0, 0)
        self.assertFalse(tablero.cuadricula[0][0].tiene_bandera)
        tablero.descubrir_celda(0, 0)
        self.assertTrue(tablero.cuadricula[0][0].esta_descubierta)

    def test_expansion_en_casilla_vacia(self):
        """Valida la expansión automática en cascada hasta la frontera de celdas con adyacencias."""
        tablero = self.preparar_tablero_con_estrategia(3, 4, [(0, 3), (2, 3)])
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
        """Verifica la victoria al revelar todas las celdas seguras sin marcar banderas."""
        tablero = self.preparar_tablero_con_estrategia(2, 2, [(1, 1)])

        tablero.descubrir_celda(0, 0)
        tablero.descubrir_celda(0, 1)
        estado = tablero.descubrir_celda(1, 0)

        self.assertEqual(estado, EstadoJuego.GANADO)
        self.assertFalse(tablero.cuadricula[1][1].tiene_bandera)
        self.assertFalse(tablero.cuadricula[1][1].esta_descubierta)

    def test_no_se_puede_jugar_despues_de_terminar_partida(self):
        """Asegura que ``alternar_bandera`` no modifique celdas una vez perdida la partida."""
        tablero = self.preparar_tablero_con_estrategia(2, 2, [(0, 0)])
        tablero.descubrir_celda(0, 0)
        self.assertEqual(tablero.estado, EstadoJuego.PERDIDO)

        tablero.alternar_bandera(1, 1)
        self.assertFalse(tablero.cuadricula[1][1].tiene_bandera)

    def test_reiniciar_tablero_con_estrategia(self):
        """Comprueba que ``reiniciar`` restablezca el estado y aplique la estrategia configurada."""
        tablero = self.preparar_tablero_con_estrategia(3, 3, [(0, 0)])
        tablero.descubrir_celda(0, 0)

        tablero.estrategia = ColocacionFija([(1, 1), (2, 2)])
        tablero.reiniciar(4, 4, 2)
        self.assertEqual(tablero.estado, EstadoJuego.JUGANDO)
        self.assertEqual((tablero.filas, tablero.columnas, tablero.minas), (4, 4, 2))
        self.assertTrue(tablero.cuadricula[1][1].tiene_mina)
        self.assertTrue(tablero.cuadricula[2][2].tiene_mina)
        minas_colocadas = sum(1 for fila in tablero.cuadricula for celda in fila if celda.tiene_mina)
        self.assertEqual(minas_colocadas, 2)

        tablero.estrategia = ColocacionAleatoria()
        tablero.reiniciar(4, 4, 3)
        self.assertEqual(tablero.estado, EstadoJuego.JUGANDO)
        minas_aleatorias = sum(1 for fila in tablero.cuadricula for celda in fila if celda.tiene_mina)
        self.assertEqual(minas_aleatorias, 3)

    def test_niveles_y_fabrica(self):
        """Valida las configuraciones de dificultad y la creación desde ``FabricaTablero``."""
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