import kivy
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.button import Button
from kivy.core.window import Window
from random import randint
from kivy.uix.label import Label

class JuegoSimple(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Crear un botón con tamaño fijo y texto
        self.boton = Button(text="Tócame!", size_hint=(None, None), size=(100, 50))
        self.add_widget(self.boton)
        
        # Posicionar el botón en una posición aleatoria al inicio
        self.mover_boton()
        
        # Inicializar el contador de puntos
        self.puntos = 0
        
        # Crear una etiqueta para mostrar los puntos en la esquina superior izquierda
        self.etiqueta_puntos = Label(text="Puntos: 0", pos=(10, Window.height - 40))
        self.add_widget(self.etiqueta_puntos)
        
        # Conectar el evento de presionar el botón a la función que suma puntos
        self.boton.bind(on_press=self.boton_presionado)
        
    def mover_boton(self):
        # Calcular límites para que el botón no salga de la ventana
        max_x = Window.width - self.boton.width
        max_y = Window.height - self.boton.height
        
        # Generar posiciones aleatorias dentro de los límites
        nueva_x = randint(0, int(max_x))
        nueva_y = randint(0, int(max_y))
        
        # Actualizar la posición del botón
        self.boton.pos = (nueva_x, nueva_y)
        
    def boton_presionado(self, instance):
        # Incrementar puntos cuando se presiona el botón
        self.puntos += 1
        
        # Actualizar el texto de la etiqueta con los puntos actuales
        self.etiqueta_puntos.text = f"Puntos: {self.puntos}"
        
        # Mover el botón a una nueva posición aleatoria
        self.mover_boton()

class MiApp(App):
    def build(self):
        return JuegoSimple()

if __name__ == "__main__":
    MiApp().run()
