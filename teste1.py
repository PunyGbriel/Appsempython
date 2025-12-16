from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.image import Image,AsyncImage
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
import random
from pygments.styles.dracula import background
from twisted.words.xish.utility import EventDispatcher

vermelho = [1, 0, 0, 1]
verde = [0, 1, 0, 1]
azul = [0, 0, 1, 1]
roxo = [1, 0, 1, 1]

class MainApp(App):
    def build(self):
        layout = BoxLayout(padding=100)
        cores = [vermelho,verde,azul,roxo]
        boton = Button(text=f'Clique em mim',
                       size_hint=(.5,.5),
                        background_color= cores[1])
        for c in range(5):
            boton2 = Button(text=f'Clique em mim #{c+1}',
                           background_color= random.choice(cores))

        label = Label(text='Ola mundo',
                      size_hint=(.5,.5),
                      pos_hint={'center_x': .5, 'center_y': .55})
        layout.add_widget(boton)
        layout.add_widget(boton2)
        layout.add_widget(label)
        return layout

if __name__== '__main__':
    app = MainApp()
    app.run()