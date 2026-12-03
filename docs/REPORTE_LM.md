# Reporte de Uso de Modelos de Lenguaje - Proyecto 2: Buscaminas

**Equipo:** Sof ft. los de pu++

**Integrantes:** Guzmán Arias Alexis Uriel, Sánchez Fragoso Sofía, Oviedo Juárez Mitsué.

## Introducción

Durante el desarrollo del Proyecto 2 utilizamos herramientas de Inteligencia Artificial, específicamente ChatGPT y Meta AI, como un apoyo para resolver dudas puntuales.

A continuación, detallamos el análisis de nuestra consulta más relevante para cumplir con los puntos solicitados:

### 1. El prompt utilizado

1. *"Estoy haciendo un buscaminas en Tkinter con MVC. Tengo problemas con la cuadrícula: los botones tienen huecos grises, el temporizador se corta y cuando cambio de nivel no se borra el tablero anterior. Además, al poner colores a los números, todos se ven grises. ¿Cómo puedo arreglarlo?"*

2. *"Tengo una matriz de nxm en python, como puedo obtener un número k de pares de coordenadas aleatorias para esa lista"*

3. *"Tengo una ventana con un temporizador, y lo estoy manejando con time.sleep(), pero la ventana se congela y no puedo hacer uso de los botones en ella en python"*

### 2. ¿Por qué decidimos usar la IA?

1. Aunque la lógica del juego ya funcionaba, la interfaz visual tenía varias fallas: los botones se veían separados y el reloj no cabía en su espacio. Al desconocer las propiedades exactas de Tkinter para corregir esto, intentamos probar consultando a ChatGPT y Meta AI para agilizar la búsqueda de soluciones de diseño que mejoraran la experiencia del usuario.

2. Mientras trabajábamos en el motor del juego, nos atoramos en la parte de calcular las coordenadas aleatorias pues estábamos sobre una matriz bidimensional. Consultamos ChatGPT para hacer más eficiente la búsqueda de respuestas.

3. Si bien, el controlador funcionaba bien, lo único que no lo hacía era el temporizador, pues quitamos varios métodos para ver qué era lo que estaba causando que la ventana se congelara y no permitiera que se hiciera click en los botones de la ventana y nos dimos cuenta que era el temporizador. Originalmente, lo manejábamos con time.sleep(), pero decidimos hacer la consulta del problema a ChatGPT para que nos pudiera explicar por qué ocurría eso concretamente.

### 3. Qué parte de la respuesta aceptamos tal cual

1. Las soluciones que nos dieron fueron directas y funcionaron de inmediato. Por un lado, implementamos `widget.destroy()` para limpiar el tablero al cambiar de nivel; asimismo, ajustamos los márgenes con `padx=1` y `pady=1` para unir los botones. Además, adoptamos la librería `ttk` para modernizar el diseño y ampliamos el ancho del temporizador para que el texto no se cortara.

2. En este caso, solamente aceptamos el método que nos propuso usar sobre todas las coordenadas posibles `random.sample()`, pues selecciona una cantidad determinada de elementos de una colección, sin repetirlos.

3. Aceptamos su explicación de que con time.sleep() bloqueaba el hilo principal de la aplicación, lo que causaba que al usar dicha función, Python dejara de ejecutar temporalmente ese hilo, y por tanto, la ventana se congelara. Intentamos su solución de intentar implementar la función de `Tkinter` llamada `after`, que permite ejecutar una acción después de cierto tiempo sin bloquear la ventana.

### 4. Qué parte corregimos o descartamos, y por qué

1. De las propuestas generadas, descartamos el uso de emojis (🚩 y 💣) porque no se renderizaban bien en el entorno de Linux, así que los cambiamos por letras con color ("F" y "X"). De igual manera, tuvimos que corregir la propiedad para pintar los números, ya que la IA sugirió usar `fg="color"`, lo cual no funcionaba correctamente (este detalle se explica a fondo en el siguiente punto).

2. Descartamos la parte en la que calculaba todas las coordenadas de la matriz, pues era más sencillo simplemente usar la función product. Además, descartamos las variantes propuestas como la de `random.choices` y `random.randrange` pues permitían coordenadas repetidas y la parte de guardar todas las coordenadas en un `set` si nuestra matriz era muy grande, por lo que no lo consideramos necesario.

3. Descartamos la clase `QTimer` pues no trabajamos con PyQt, y por una razón similar, descartamos `Clock.schedule_interval()` con Kivy y construir el bucle manual. Además, tuvimos que modificar la solución agregando un identificador que se guardaba después de la ejecución de la función `after()` para después poder usar la función `after_cancel()` para que se detuviera el temporizador cuando el juego terminaba.

### 5. Caso en el que el modelo se equivocó (y cómo lo detectamos)

1. El error más significativo de la IA ocurrió al intentar colorear los números del 1 al 8. Nos dio la instrucción de usar `fg="color"`, pero al correr el juego notamos que todos los números se veían grises. Al investigar, descubrimos que como el botón se desactiva (`state="disabled"`) al ser descubierto, Tkinter ignora el color de `fg`. Para solucionarlo, revisamos la documentación de Tkinter y aplicamos el parámetro correcto: `disabledforeground`, logrando así que los números mostraran sus colores clásicos.

2. En el caso de errores, no detectamos ninguno significativo, pues después de descartar las opciones que no nos servían y quedarnos con `random.sample()`, la solución que proponía para calcular las minas era muy parecida a la que hicimos, solo que nuestra solución nos pareció un poco más legible.

3. En este caso, el único detalle era que nunca detenía el temporizador ni mencionaba cómo hacerlo, pero como solamente preguntamos la duda concreta para saber el por qué ocurría lo de la ventana congelándose por el temporizador y si había alguna otra función que nos hubiera podido ayudar, nosotros escribimos la solución completamente, simplemente usando la función propuesta, por lo que no consideramos que tuviera errores que afectaran en nuestro código.

### Conclusión

En resumen, ChatGPT y Meta AI nos ayudaron a pulir el diseño visual y a ahorrar tiempo de búsqueda para problemas conretos con el controlador y el modelo. Sin embargo, al ir probando las distintas ideas que nos daban, nos dimos cuenta de que no todas funcionaban a la primera y que requerían ajustes propios. Al final, el motor del juego y su integración son completamente producto de nuestro razonamiento, de las pruebas que hicimos y del trabajo en equipo.