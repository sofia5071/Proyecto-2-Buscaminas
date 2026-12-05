# Reporte Técnico - Proyecto 2: Buscaminas

## 1. Definición del problema
Para entender este proyecto, imaginemos que vamos a construir una máquina de Buscaminas.
* **¿Qué recibe la máquina (Entrada)?** Recibe las decisiones del jugador: qué nivel de dificultad quiere jugar (Fácil, Medio o Difícil) y los clics que hace con el ratón (clic izquierdo para abrir casillas, clic derecho para poner banderas).
* **¿Qué produce la máquina (Salida)?** Una pantalla interactiva que muestra el tablero. La máquina debe avisar si el jugador destapó una casilla vacía, un número (que indica cuántas minas hay alrededor), si el jugador pisó una mina (Derrota) o si logró destapar todo lo seguro (Victoria), mostrando un reloj con el tiempo transcurrido.

## 2. Arsenal (Herramientas usadas)
Para construir esta máquina usamos dos herramientas principales:
* **Python 3 (El lenguaje de programación):** Lo elegimos porque es muy fácil de leer además de ser ordenado, y permitirnos separar el código en los distintos módulos usados (`modelo`, `vista`, `controlador`).
* **Tkinter (La interfaz gráfica):** Es la herramienta que nos permite dibujar ventanas, botones y cuadros en la pantalla. Lo elegimos porque **ya viene instalada** por defecto en Python. Así, cuando alguien quiera probar nuestro juego, no tendrá que descargar ni instalar nada extra; solo le dará "Ejecutar" y la ventana aparecerá.

## 3. Análisis del problema (Retos y Reglas)
Antes de programar, identificamos varios retos (casos límite) que teníamos que resolver:
* **El reto de las orillas:** Cuando el jugador abre una casilla vacía, el juego debe abrir automáticamente las casillas de al lado. Pero, ¿qué pasa si la casilla está pegada a la pared de la pantalla? Tuvimos que programar el motor para que detecte los bordes y no intente buscar casillas "más allá" de la pantalla, lo que causaría un error en el programa.
* **El reto de las banderas y fin de la partida:** Si el jugador pone una bandera (marcando una posible mina), el juego no debe permitirle abrir esa casilla por accidente. Además, si el jugador pone una bandera en un lugar equivocado, no debe perder; simplemente puede quitarla y seguir jugando. Además, no es necesario que la primera casilla descubierta sea segura y una vez que se pierda, se tendrán que revelar todas las casillas con minas.
* **El reto del reloj:** El cronómetro no debe empezar a correr apenas se abre el juego, sino hasta que el jugador hace su primer clic. Debe detenerse en seco si el jugador gana o pierde.

**Requisitos funcionales:** Tener 3 niveles de dificultad, abrir casillas vacías en cadena, poner y quitar banderas, detección de si el jugador gana o pierde.
**Requisitos no funcionales:** El juego debe ser fluido (sin trabas), el código debe estar ordenado y el motor debe funcionar incluso si no existiera la interfaz gráfica.

## 4. Patrones de diseño
Un "patrón de diseño" es una receta o solución probada para resolver un problema común. En nuestro proyecto usamos dos:

- **El patrón "Strategy" (Estrategia):**
  - *El problema:* La forma de colocar las minas en el tablero estaba fija dentro de `Tablero.reiniciar`, lo que hacía difícil cambiar cómo se colocaban las minas y dificultaba probar escenarios fijos o específicos sin depender del azar.
  - *La solución:* Creamos una interfaz abstracta `EstrategiaColocacionMinas` con `obtener_coordenadas()` e implementaciones intercambiables como `ColocacionAleatoria` y `ColocacionFija`, inyectando la estrategia en `Tablero` para variar la colocación sin modificar el motor del juego.
  - *Por qué se eligió sobre otras alternativas:* Usar booleanos o condicionales `if/else` dentro de `Tablero` concentraría lógicas distintas en el motor y obligaría a modificarlo cada vez que se agregara una forma nueva de distribuir minas. Con *Strategy*, cada algoritmo queda aislado y es fácil cambiarlo en ejecución o en pruebas.
  - *Dónde se aplica en el código:* En `modelo/estrategia_minas.py` (`EstrategiaColocacionMinas`, `ColocacionAleatoria` y `ColocacionFija`), en `modelo/tablero.py` (`Tablero.__init__` y `Tablero.reiniciar`) y en `tests/testTablero.py` al construir tableros de prueba con `ColocacionFija` y alternar estrategias al reiniciar.

- **El patrón "Factory" (Fábrica):**
  - *El problema:* Cuando el jugador inicia el juego o cambia de dificultad, se buscaba la clase de nivel, sus filas, columnas y minas, y se construía un nuevo `Tablero`. Como se hacía en varios lugares, provocaba que el controlador estuviera más acoplado.
  - *La solución:* Creamos `FabricaTablero` con `crear_por_nivel()` y `crear_por_nombre()` para unificar la creación del tablero y su instancia de `NivelDificultad` correspondiente. Así, el controlador sólo pide lo que necesita a la fábrica y recibe el tablero configurado.

## 5. Diagrama de clases de la solución
El siguiente diagrama muestra cómo se comunican las tres capas arquitectónicas del proyecto (Modelo, Vista y Controlador), demostrando que la interfaz y el motor están completamente desacoplados.

```mermaid
classDiagram
    class ControladorBuscaminas {
        -Tablero modelo
        -VistaBuscaminas vista
        -NivelDificultad nivel
        +iniciar_juego()
        +cambiar_dificultad(nombre_nivel_dificultad)
        +manejar_click_izquierdo(fila, columna)
        +manejar_click_derecho(fila, columna)
        +actualizar_tablero()
    }

    class VistaBuscaminas {
        -list[list[Button]] botones
        +set_callbacks(on_izquierdo, on_derecho, on_nuevo, on_dificultad)
        +construir_tablero(filas, columnas)
        +actualizar_celda(f, c, estado_visual)
        +actualizar_temporizador(segundos)
        +bloquear_tablero()
        +mostrar_mensaje_fin(ganar)
    }

    class FabricaTablero {
        +dict Niveles
        +crear_por_nivel(nivel) Tablero
        +crear_por_nombre(nombre_nivel) tuple
    }

    class NivelDificultad {
        <<abstract>>
        +obtener_configuracion() tuple[int, int, int]
    }

    class Facil {
        +obtener_configuracion() tuple[int, int, int]
    }

    class Medio {
        +obtener_configuracion() tuple[int, int, int]
    }

    class Dificil {
        +obtener_configuracion() tuple[int, int, int]
    }

    class EstrategiaColocacionMinas {
        <<abstract>>
        +obtener_coordenadas(filas, columnas, minas) list[tuple[int, int]]
    }

    class ColocacionAleatoria {
        +obtener_coordenadas(filas, columnas, minas) list[tuple[int, int]]
    }

    class ColocacionFija {
        -list[tuple[int, int]] coordenadas
        +obtener_coordenadas(filas, columnas, minas) list[tuple[int, int]]
    }

    class Tablero {
        -int filas
        -int columnas
        -int minas
        -EstadoJuego estado
        -list[list[Celda]] cuadricula
        -EstrategiaColocacionMinas estrategia
        +reiniciar(filas, columnas, minas)
        +descubrir_celda(fila, columna)
        +alternar_bandera(fila, columna)
    }

    class Celda {
        +bool tiene_mina
        +bool tiene_bandera
        +bool esta_descubierta
        +int minas_adyacentes
    }

    ControladorBuscaminas --> VistaBuscaminas : registra callbacks y actualiza
    ControladorBuscaminas --> Tablero : realiza acciones sobre el modelo
    ControladorBuscaminas --> NivelDificultad : consulta configuración
    ControladorBuscaminas --> FabricaTablero : solicita tableros
    FabricaTablero ..> Tablero : crea
    FabricaTablero ..> NivelDificultad : instancia niveles
    NivelDificultad <|-- Facil
    NivelDificultad <|-- Medio
    NivelDificultad <|-- Dificil
    Tablero --> EstrategiaColocacionMinas : delega colocación de minas
    EstrategiaColocacionMinas <|-- ColocacionAleatoria
    EstrategiaColocacionMinas <|-- ColocacionFija
    Tablero *-- Celda : contiene