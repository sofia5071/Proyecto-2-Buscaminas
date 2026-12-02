# Reporte de Uso de Modelos de Lenguaje - Proyecto 2: Buscaminas

**Equipo:** Sof ft. los de pu++

**Integrantes:** Guzmán Arias Alexis Uriel, Sánchez Fragoso Sofía, Oviedo Juárez Mitsué.

## Introducción

Durante el desarrollo del Proyecto 2 utilizamos herramientas de Inteligencia Artificial, específicamente ChatGPT y Meta AI, como un apoyo para resolver dudas puntuales. Cabe aclarar que limitamos su uso exclusivamente a la Vista (la interfaz en Tkinter), mientras que la lógica del Modelo (minas y expansión) y el Controlador (temporizador y eventos) fueron programados manualmente por el equipo.

A continuación, detallamos el análisis de nuestra consulta más relevante para cumplir con los puntos solicitados:

### 1. El prompt utilizado

*"Estoy haciendo un buscaminas en Tkinter con MVC. Tengo problemas con la cuadrícula: los botones tienen huecos grises, el temporizador se corta y cuando cambio de nivel no se borra el tablero anterior. Además, al poner colores a los números, todos se ven grises. ¿Cómo puedo arreglarlo?"*

### 2. ¿Por qué decidimos usar la IA?

Aunque la lógica del juego ya funcionaba, la interfaz visual tenía varias fallas: los botones se veían separados y el reloj no cabía en su espacio. Al desconocer las propiedades exactas de Tkinter para corregir esto, intentamos probar consultando a ChatGPT y Meta AI para agilizar la búsqueda de soluciones de diseño que mejoraran la experiencia del usuario.

### 3. Qué parte de la respuesta aceptamos tal cual

Las soluciones que nos dieron fueron directas y funcionaron de inmediato. Por un lado, implementamos `widget.destroy()` para limpiar el tablero al cambiar de nivel; asimismo, ajustamos los márgenes con `padx=1` y `pady=1` para unir los botones. Además, adoptamos la librería `ttk` para modernizar el diseño y ampliamos el ancho del temporizador para que el texto no se cortara.

### 4. Qué parte corregimos o descartamos, y por qué

De las propuestas generadas, descartamos el uso de emojis (🚩 y 💣) porque no se renderizaban bien en el entorno de Linux, así que los cambiamos por letras con color ("F" y "X"). De igual manera, tuvimos que corregir la propiedad para pintar los números, ya que la IA sugirió usar `fg="color"`, lo cual no funcionaba correctamente (este detalle se explica a fondo en el siguiente punto).

### 5. Caso en el que el modelo se equivocó (y cómo lo detectamos)

El error más significativo de la IA ocurrió al intentar colorear los números del 1 al 8. Nos dio la instrucción de usar `fg="color"`, pero al correr el juego notamos que todos los números se veían grises. Al investigar, descubrimos que como el botón se desactiva (`state="disabled"`) al ser descubierto, Tkinter ignora el color de `fg`. Para solucionarlo, revisamos la documentación de Tkinter y aplicamos el parámetro correcto: `disabledforeground`, logrando así que los números mostraran sus colores clásicos.

### Conclusión

En resumen, ChatGPT y Meta AI nos ayudaron a pulir el diseño visual y a ahorrar tiempo de búsqueda. Sin embargo, al ir probando las distintas ideas que nos daban, nos dimos cuenta de que no todas funcionaban a la primera y que requerían ajustes propios. Al final, el motor del juego y su integración son completamente producto de nuestro razonamiento, de las pruebas que hicimos y del trabajo en equipo.