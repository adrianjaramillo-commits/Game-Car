from kivy.app import App
from kivy.uix.widget import Widget
from kivy.properties import NumericProperty, ObjectProperty
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.lang import Builder  # Para cargar el archivo .kv
from random import randint

# Cargar el archivo .kv que define la UI
Builder.load_file('juego_2.kv')

class Carrito(Widget):
    """
    Clase que representa el carrito controlado por el jugador.
    Propósito: Maneja la posición y tamaño del carrito, pero el dibujo se hace en .kv.
    """
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size = (100, 50)  # Tamaño del carrito (ancho, alto)
        print("Carrito creado")  # Depuración: indica que el carrito se inicializó

class Objeto(Widget):
    """
    Clase que representa los objetos que caen desde arriba.
    Propósito: Maneja la velocidad y movimiento del objeto; el dibujo se hace en .kv.
    """
    velocity_y = NumericProperty(0)  # Velocidad vertical (caída)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size = (50, 50)  # Tamaño del objeto

    def mover(self):
        """
        Método que actualiza la posición del objeto hacia abajo según su velocidad.
        Propósito: Simula la caída del objeto en cada frame.
        """
        self.y += self.velocity_y

class Juego(Widget):
    """
    Clase principal del juego que coordina la lógica, eventos y referencias a widgets.
    Propósito: Maneja el loop del juego, colisiones, puntuación, vidas y fin del juego.
    """
    score = NumericProperty(0)  # Puntuación inicial
    lives = NumericProperty(10)  # Vidas iniciales (propiedad para binding en .kv)
    objeto = ObjectProperty(None)  # Referencia al objeto cayendo (definido en .kv)
    carrito = ObjectProperty(None)  # Referencia al carrito (definido en .kv)
    label_puntos = ObjectProperty(None)  # Referencia a la etiqueta de puntos (definido en .kv)
    label_vidas = ObjectProperty(None)  # Referencia a la etiqueta de vidas (definido en .kv)
    mensaje_fin = ObjectProperty(None)  # Referencia al mensaje de fin (definido en .kv)
    mensaje_perdida = ObjectProperty(None)  # Referencia al mensaje de pérdida (definido en .kv)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.juego_terminado = False  # Bandera para saber si el juego terminó
        self.lives = 10  # Contador de vidas iniciales
        # Programar que la función update se llame 60 veces por segundo
        Clock.schedule_interval(self.update, 1.0 / 60.0)
        # Inicializar posiciones después de que .kv cargue
        self.bind(size=self.on_size)
        self.on_size()  # Llamar inicialmente
        self.reset_objeto()  # Resetear objeto al inicio

    def on_size(self, *args):
        """
        Método llamado cuando cambia el tamaño del widget.
        Propósito: Posiciona el carrito en el centro horizontal y cerca del fondo.
        """
        if self.carrito:
            self.carrito.pos = (self.width / 2 - self.carrito.width / 2, 50)
            print(f"Carrito pos set to: {self.carrito.pos}")  # Depuración

    def reset_objeto(self):
        """
        Método para reiniciar el objeto en una posición aleatoria arriba.
        Propósito: Prepara el objeto para una nueva caída, asignando velocidad inicial si es necesario.
        """
        if self.objeto:
            self.objeto.pos = (randint(0, int(self.width - self.objeto.width)), self.height)
            if self.objeto.velocity_y == 0:
                self.objeto.velocity_y = -4  # Velocidad inicial (cae hacia abajo)

    def on_touch_move(self, touch):
        """
        Método para manejar el movimiento táctil/mouse.
        Propósito: Mueve el carrito horizontalmente, limitando para que no salga de la pantalla.
        """
        if self.juego_terminado or not self.carrito:
            return
        x = touch.x - self.carrito.width / 2
        if x < 0:
            x = 0
        if x > self.width - self.carrito.width:
            x = self.width - self.carrito.width
        self.carrito.x = x

    def update(self, dt):
        """
        Método principal del loop del juego, llamado 60 veces por segundo.
        Propósito: Actualiza el estado del juego: mueve objetos, verifica colisiones, actualiza puntuación/vidas.
        """
        if self.juego_terminado or not self.objeto or not self.carrito:
            return
        self.objeto.mover()  # Mover el objeto
        # Verificar colisión con el carrito
        if self.objeto.collide_widget(self.carrito):
            self.score += 1
            if self.label_puntos:
                self.label_puntos.text = f"PUNTOS: {self.score}"
            print(f"Puntos: {self.score}")  # Depuración
            # Aumentar velocidad hasta límite
            if self.objeto.velocity_y > -15:
                self.objeto.velocity_y -= 0.5
            self.reset_objeto()
            if self.score >= 50:
                self.terminar_juego()
        # Si el objeto sale por abajo
        if self.objeto.y < 0:
            self.lives -= 1
            if self.label_vidas:
                self.label_vidas.text = f"VIDAS: {self.lives}"
            if self.lives <= 0:
                self.terminar_juego_perdida()
            else:
                self.reset_objeto()

    def terminar_juego(self):
        """
        Método para terminar el juego con victoria.
        Propósito: Marca el juego como terminado y muestra mensaje de felicitaciones.
        """
        self.juego_terminado = True
        if self.mensaje_fin:
            self.mensaje_fin.text = "¡FELICIDADES!\nCompletaste los 50 puntos"
        print("Juego terminado: 50 puntos alcanzados.")

    def terminar_juego_perdida(self):
        """
        Método para terminar el juego con derrota.
        Propósito: Marca el juego como terminado y muestra mensaje de pérdida.
        """
        self.juego_terminado = True
        if self.mensaje_perdida:
            self.mensaje_perdida.text = "¡PERDISTE!\nTe quedaste sin vidas"
        print("Juego perdido: sin vidas.")

class MiJuegoApp(App):
    """
    Clase de la aplicación Kivy.
    Propósito: Inicializa la ventana y retorna el widget principal del juego.
    """
    def build(self):
        Window.size = (400, 600)  # Establecer tamaño de ventana
        return Juego()  # Retornar la instancia del juego

# Código para ejecutar la aplicación si este archivo se corre directamente
if __name__ == '__main__':
    MiJuegoApp().run()
