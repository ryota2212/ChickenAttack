Duck Attack – Juego en Python con Pygame

Bueno para explicar este juego llamado Duck Attack un videojuego creado con Python y Pygame, donde controlas una nave espacial que debe evitar los huevos lanzados por patos enemigos mientras disparas para acabar con cada uno de ellos. Este proyecto fue desarrollado como trabajo práctico para ver el uso de Pygame, funciones personalizadas, manejo de sprites, animaciones, colisiones y sistemas de menú yo juan camilo lopez me base en un juego ya hecho para realizarlo un juego que jugaba en mi infancia y quise hacer una simulacion de ese juego aqui en este proyecto usando algunas funciones que el evaluador solicito.

Características del Juego

El juego cuenta con un menú Principal totalmente funcional.

Control de la nave espacial con movimiento.

La nave puede disparar proyectiles.

Enemigos tipo patos que se mueven y lanzan huevos.

Un sistema que simula:

Balas y patos

Huevos y nave

La nave explota al ser golpeada y muestra “FIN DEL JUEGO”.

Lo realice siguiendo las indicaciones solo con el uso de Pygame (no PGZero).

Código organizado usando funciones personalizadas.

 Controles
Acción	Tecla
Mover nave a la izquierda	←
Mover nave a la derecha	→
Disparar	Barra espaciadora
Iniciar juego	Click en “Jugar” en el menú
 Objetivo del Juego

Sobrevive la mayor cantidad de tiempo esquivando los huevos y destruyendo patos.
Si un huevo golpea la nave, explota y el juego termina.

 Requisitos

Debes tener instalado:

Python 3.13
con la funcion pygame


Instalar pygame:

Asi hice la instalacion de esta funcion en el cmd (pip install pygame) me parecio muy interesante ya que no habia trabajado con esa funcion en python me parecio de lo mas interesante.

 Cómo Ejecutar el Juego

Descarga o clona el proyecto.

Asegúrate de tener instalado pygame.

Ejecuta el archivo principal:

python main.py


ESTRUCTURA FUNCIONAL
📂 Proyecto
📁 PROYECTOPYGAME
 ├── main.py
 ├── README.md
 ├── img/
 │    ├── nave.png
 │    ├── pato.png
 │    ├── huevo.png
 │    ├── explosion.png



Funciones Principales Implementadas

El proyecto utiliza múltiples funciones personalizadas, tales como:

mostrar_menu()

jugar()

mover_nave()

disparar()

mover_patos()

mover_huevos()

generar_huevo()

detectar_colisiones()

mostrar_explosion()



🧑‍💻 Autor: JUAN CAMILO LOPEZ GALEANO