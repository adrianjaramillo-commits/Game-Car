from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label  # Para mostrar texto en pantalla
from kivy.properties import NumericProperty
from kivy.clock import Clock  # Para actualizar el juego muchas veces por segundo
from kivy.core.window import Window  # Para cambiar tamaño de ventana
from kivy.graphics import Color, Rectangle  # Para dibujar formas (rectángulos)
from random import randint  # Para posiciones aleatorias

# Definimos el tamaño de la ventana del juego (ancho x alto)
# Window.size = (400, 600)  # Movido al app

class Carrito(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size = (100, 50)  # Tamaño del carrito (ancho, alto)
        # Dibujamos un rectángulo negro para mayor visibilidad
        with self.canvas:
            Color(0, 0, 0, 1)  # Negro opaco
            self.rect = Rectangle(pos=self.pos, size=self.size)
        # Actualizamos el rectángulo cuando cambia posición o tamaño
        self.bind(pos=self.update_rect, size=self.update_rect)
        print("Carrito creado")
        self.update_rect()  # Llamar inicialmente para actualizar el rect

    def update_rect(self, *args):
        # Actualiza la posición y tamaño del rectángulo para que coincida con el widget
        self.rect.pos = self.pos
        self.rect.size = self.size
        self.canvas.ask_update()  # Forzar actualización del canvas
        print(f"Rect actualizado: pos={self.rect.pos}, size={self.rect.size}")

class Objeto(Widget):
    velocity_y = NumericProperty(0)  # Velocidad vertical (caída)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size = (50, 50)  # Tamaño del objeto
        # Dibujamos un rectángulo rojo para representar el objeto
        with self.canvas:
            Color(1, 0, 0)  # Rojo
            self.rect = Rectangle(pos=self.pos, size=self.size)
        # Actualizamos el rectángulo cuando cambia posición o tamaño
        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size

    def mover(self):
        # Mueve el objeto hacia abajo según su velocidad
        self.y += self.velocity_y

class Juego(Widget):
    score = NumericProperty(0)  # Puntuación inicial

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Dibujar fondo blanco para la ventana para que todo se vea mejor
        with self.canvas.before:
            Color(1, 1, 1, 1)  # Blanco opaco
            self.bg = Rectangle(size=self.size, pos=self.pos)
        self.bind(size=self.update_bg, pos=self.update_bg)

        # Crear el objeto que cae (lo agregamos primero para que el carrito quede encima)
        self.objeto = Objeto()
        self.add_widget(self.objeto)  # Agregar objeto a la ventana

        # Crear el carrito
        self.carrito = Carrito()
        self.add_widget(self.carrito)  # Agregar carrito encima del objeto

        # Crear etiqueta para mostrar la puntuación arriba
        self.label_puntos = Label(
            text="PUNTOS: 0",  # Texto inicial
            font_size='24sp',  # Tamaño de letra
            color=(0, 0, 0, 1),  # Color negro (para que se vea en fondo blanco)
            pos=(0, 500),  # Posición fija: arriba
            size=(400, 60)  # Tamaño fijo
        )
        self.add_widget(self.label_puntos)  # Agregar etiqueta a la ventana

        # Crear etiqueta para mostrar las vidas
        self.label_vidas = Label(
            text="VIDAS: 10",  # Texto inicial
            font_size='24sp',  # Tamaño de letra
            color=(0, 0, 0, 1),  # Color negro (para que se vea en fondo blanco)
            pos=(0, 450),  # Posición fija: abajo de puntos
            size=(400, 60)  # Tamaño fijo
        )
        self.add_widget(self.label_vidas)  # Agregar etiqueta a la ventana

        # Crear etiqueta para mensaje de fin del juego
        self.mensaje_fin = Label(
            text="",  # Texto vacío al inicio
            font_size='24sp',  # Tamaño de letra aumentado
            color=(0, 0, 0, 1),  # Color negro
            pos=(0, 200),  # Posición fija: izquierda 0, abajo 200
            size=(400, 100),  # Tamaño fijo: ancho completo, altura 100
            text_size=(400, None),  # Limitar ancho del texto
            halign='center',  # Centrar horizontalmente el texto
            valign='middle'  # Centrar verticalmente el texto
        )
        self.add_widget(self.mensaje_fin)  # Agregar mensaje de fin

        # Crear etiqueta para mensaje de pérdida del juego
        self.mensaje_perdida = Label(
            text="",  # Texto vacío al inicio
            font_size='24sp',  # Tamaño de letra aumentado
            color=(0, 0, 0, 1),  # Color negro
            pos=(0, 150),  # Posición fija: abajo del mensaje de fin
            size=(400, 100),  # Tamaño fijo: ancho completo, altura 100
            text_size=(400, None),  # Limitar ancho del texto
            halign='center',  # Centrar horizontalmente el texto
            valign='middle'  # Centrar verticalmente el texto
        )
        self.add_widget(self.mensaje_perdida)  # Agregar mensaje de pérdida

        # Enlazar evento para posicionar el carrito cuando cambie el tamaño
        self.bind(size=self.on_size)

        # Llamar on_size inicialmente para posicionar el carrito
        self.on_size()

        # Resetear objeto después de on_size para que use el tamaño correcto
        self.reset_objeto()

        self.juego_terminado = False  # Bandera para saber si el juego terminó
        self.lives = 10  # Contador de vidas

        # Programar que la función update se llame 60 veces por segundo
        Clock.schedule_interval(self.update, 1.0 / 60.0)

    def update_bg(self, *args):
        # Actualiza el fondo cuando cambia el tamaño
        self.bg.size = self.size
        self.bg.pos = self.pos

    def on_size(self, *args):
        # Se llama cuando el widget cambia de tamaño
        # Posiciona el carrito en el centro horizontal y a 50 píxeles del fondo
        print(f"on_size called: width={self.width}, height={self.height}")
        self.carrito.pos = (self.width / 2 - self.carrito.width / 2, 50)
        print(f"Carrito pos set to: {self.carrito.pos}")
        # Forzar actualización del canvas para que se dibuje bien
        self.carrito.canvas.ask_update()

    def reset_objeto(self):
        # Poner el objeto en una posición aleatoria arriba de la ventana
        self.objeto.pos = (randint(0, self.width - self.objeto.width), self.height)
        # Si es la primera vez, darle velocidad inicial
        if not hasattr(self.objeto, 'velocity_y') or self.objeto.velocity_y == 0:
            self.objeto.velocity_y = -4  # Velocidad inicial (cae hacia abajo)
        # Si ya tiene velocidad, no la cambiamos para mantener dificultad

    def on_touch_move(self, touch):
        # Solo mover el carrito si el juego no terminó
        if self.juego_terminado:
            return
        # Cuando mueves el mouse o tocas la pantalla, mover el carrito horizontalmente
        x = touch.x - self.carrito.width / 2  # Centrar carrito en el dedo/mouse
        # Limitar para que no salga de la pantalla por la izquierda
        if x < 0:
            x = 0
        # Limitar para que no salga por la derecha
        if x > self.width - self.carrito.width:
            x = self.width - self.carrito.width
        self.carrito.x = x  # Mover carrito a la nueva posición

    def update(self, dt):
        # Esta función se llama 60 veces por segundo para actualizar el juego
        # No hacer nada si el juego terminó
        if self.juego_terminado:
            return

        self.objeto.mover()  # Mover el objeto hacia abajo

        # Revisar si el objeto tocó el carrito (colisión)
        if self.objeto.collide_widget(self.carrito):
            self.score += 1  # Sumar un punto
            self.label_puntos.text = f"PUNTOS: {self.score}"  # Actualizar texto en pantalla
            print(f"Puntos: {self.score}")  # También imprimir en consola (opcional)

            # Aumentar la velocidad para que el juego sea más difícil, hasta un límite
            if self.objeto.velocity_y > -15:  # No hacerlo demasiado rápido
                self.objeto.velocity_y -= 0.5  # Aumentar velocidad (cae más rápido)

            self.reset_objeto()  # Volver a poner el objeto arriba

            # Si se alcanzan 50 puntos, terminar el juego
            if self.score >= 50:
                self.terminar_juego()

        # Si el objeto se sale por abajo sin atraparlo, descontar vida y reiniciarlo arriba
        if self.objeto.y < 0:
            self.lives -= 1
            self.label_vidas.text = f"VIDAS: {self.lives}"  # Actualizar texto en pantalla
            if self.lives <= 0:
                self.terminar_juego_perdida()
            else:
                self.reset_objeto()

    def terminar_juego(self):
        # Esta función se llama cuando se alcanzan 50 puntos
        self.juego_terminado = True  # Marcar el juego como terminado
        self.mensaje_fin.text = "¡FELICIDADES!\nCompletaste los 50 puntos"  # Mostrar mensaje de victoria corregido
        print("Juego terminado: 50 puntos alcanzados.")  # Imprimir en consola que el juego terminó

    def terminar_juego_perdida(self):
        # Esta función se llama cuando se quedan sin vidas
        self.juego_terminado = True  # Marcar el juego como terminado
        self.mensaje_perdida.text = "¡PERDISTE!\nTe quedaste sin vidas"  # Mostrar mensaje de derrota
        print("Juego perdido: sin vidas.")  # Imprimir en consola que el juego terminó

class MiJuegoApp(App):
    def build(self):
        Window.size = (400, 600)  # Establecer tamaño de ventana aquí
        return Juego()  # Mostrar la ventana del juego

# Código para ejecutar el juego si este archivo se corre directamente
if __name__ == '__main__':
    MiJuegoApp().run()


