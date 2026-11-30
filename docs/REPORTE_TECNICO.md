# Reporte Técnico - Proyecto 2: Buscaminas

## 1. Definición del problema
Para entender este proyecto, imaginemos que vamos a construir una máquina de Buscaminas.
* **¿Qué recibe la máquina (Entrada)?** Recibe las decisiones del jugador: qué nivel de dificultad quiere jugar (Fácil, Medio o Difícil) y los clics que hace con el ratón (clic izquierdo para abrir casillas, clic derecho para poner banderas).
* **¿Qué produce la máquina (Salida)?** Una pantalla interactiva que muestra el tablero. La máquina debe avisar si el jugador destapó una casilla vacía, un número (que indica cuántas minas hay alrededor), si el jugador pisó una mina (Derrota) o si logró destapar todo lo seguro (Victoria), mostrando un reloj con el tiempo transcurrido.

## 2. Arsenal (Herramientas usadas)
Para construir esta máquina usamos dos herramientas principales:
* **Python 3 (El lenguaje de programación):** Es el "idioma" en el que le hablamos a la computadora. Lo elegimos porque es muy fácil de leer ademas es ordenado, y nos permite separar el código en "piezas" lógicas (como si fueran piezas de un Lego) sin que se haga un desastre.
* **Tkinter (La interfaz gráfica):** Es la herramienta que nos permite dibujar ventanas, botones y cuadros en la pantalla. Lo elegimos porque **ya viene instalada** por defecto en Python. Así, cuando alguien quiera probar nuestro juego, no tendrá que descargar ni instalar nada extra; solo le dará "Ejecutar" y la ventana aparecerá.

## 3. Análisis del problema (Retos y Reglas)
Antes de programar, identificamos varios retos (casos límite) que teníamos que resolver:
* **El reto de las orillas:** Cuando el jugador abre una casilla vacía, el juego debe abrir automáticamente las casillas de al lado. Pero, ¿qué pasa si la casilla está pegada a la pared de la pantalla? Tuvimos que programar el motor para que detecte los bordes y no intente buscar casillas "más allá" de la pantalla, lo que causaría un error en el programa.
* **El reto de las banderas:** Si el jugador pone una bandera (marcando una posible mina), el juego no debe permitirle abrir esa casilla por accidente. Además, si el jugador pone una bandera en un lugar equivocado, no debe perder; simplemente puede quitarla y seguir jugando.
* **El reto del reloj:** El cronómetro no debe empezar a correr apenas se abre el juego, sino hasta que el jugador hace su primer clic. Debe detenerse en seco si el jugador gana o pierde.

**Requisitos funcionales:** Tener 3 niveles de dificultad, abrir casillas vacías en cadena, poner banderas, y detectar si el jugador gana o pierde.
**Requisitos no funcionales:** El juego debe ser fluido (sin trabas), el código debe estar ordenado y el motor debe funcionar incluso si no existiera la interfaz gráfica.

## 4. Patrones de diseño
Un "patrón de diseño" es una receta o solución probada para resolver un problema común. En nuestro proyecto usamos dos:

* **El patrón "Strategy" (Estrategia):**
  * *El problema:* Cuando iniciamos el juego, las minas se esconden al azar. Pero cuando hicimos las pruebas automáticas, necesitábamos que las minas estuvieran en posiciones fijas para saber si la prueba funcionaba.
  * *La solución:* En lugar de tener un código enredado con muchos "Si pasa esto, haz aquello", creamos dos "estrategias" de colocar minas: una **Aleatoria** (para jugar de verdad) y una **Fija** (para hacer pruebas). El motor del juego recibe la estrategia y la aplica. Así, podemos cambiar la forma de colocar minas sin modificar el motor.

* **El patrón "Observer" (Observador) aplicado a MVC:**
  * *El problema:* El motor del juego (Modelo) está cambiando todo el tiempo (se abren casillas, se pierde, etc.). Pero la pantalla (Vista) no debe saber cómo funciona el motor por dentro, y el motor no debe saber cómo dibujar ventanas. Si los mezclamos, el código se vuelve un caos imposible de arreglar.
  * *La solución:* Separamos el proyecto en dos grandes bloques. La **Vista** (la pantalla) solo se dedica a "escuchar" los clics y a avisar: *"¡Oye, alguien hizo clic aquí!"*. El **Modelo** (el motor) hace los cálculos. (Nota: En el futuro, un Controlador será el mensajero que lleve las órdenes del jugador al motor y las respuestas del motor a la pantalla).

## 5. Diagrama de clases de la solución
El siguiente diagrama muestra cómo se comunican las tres capas arquitectónicas del proyecto (Modelo, Vista y Controlador), demostrando que la interfaz y el motor están completamente desacoplados.

```mermaid
classDiagram
    class Controlador {
        +VistaBuscaminas vista
        +Tablero modelo
        +iniciar_juego()
        +manejar_click_izquierdo(f, c)
        +manejar_click_derecho(f, c)
        +actualizar_tablero()
    }
    
    class VistaBuscaminas {
        +set_callbacks()
        +construir_tablero(filas, columnas)
        +actualizar_celda(f, c, estado)
        +actualizar_temporizador(seg)
        +bloquear_tablero()
    }
    
    class Tablero {
        +Celda[][] cuadricula
        +Estrategia estrategia
        +descubrir_celda(f, c)
        +alternar_bandera(f, c)
    }
    
    class Celda {
        +bool tiene_mina
        +int minas_adyacentes
        +bool esta_descubierta
        +bool tiene_bandera
    }
    
    class Estrategia {
        <<interface>>
        +colocar(filas, columnas, minas)
    }
    
    class ColocadorAleatorio {
        +colocar()
    }
    
    class ColocadorFijo {
        +colocar()
    }

    Controlador --> VistaBuscaminas : maneja eventos
    Controlador --> Tablero : actualiza estado
    Tablero *-- Celda : contiene
    Tablero o-- Estrategia : usa
    Estrategia <|-- ColocadorAleatorio
    Estrategia <|-- ColocadorFijo

