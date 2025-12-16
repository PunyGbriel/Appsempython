from holoviews.plotting.bokeh.styles import font_size
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class Calculadora(App):
    def build(self):
        self.operadores= ['/','*','+', '-']
        self.last_was_operator= None
        self.last_button = None
        main_layout= BoxLayout(orientation='vertical')
        self.resultado= TextInput(
            multiline=False, readonly=True, halign='right', font_size=55
        )
        main_layout.add_widget(self.resultado)
        buttons= [
            ['7','8','9','/'],
            ['4','5','6','*'],
            ['1','2','3','-'],
            ['.','0','C','+'],
        ]
        for c in buttons:
            h_layout= BoxLayout()
            for texto in c:
                button = Button(
                    text=texto,
                    pos_hint={'center_x':0.5,'center_y':0.5},
                )
                button.bind(on_press=self.on_button_press)
                h_layout.add_widget(button)
            main_layout.add_widget(h_layout)
        igual_button= Button(
            text='=', pos_hint={'center_x':0.5, 'center_y':0.5}
        )
        igual_button.bind(on_press=self.on_resultado)
        main_layout.add_widget(igual_button)

        return main_layout
    def on_button_press(self, instance):
        current= self.resultado.text
        button_text= instance.text

        if button_text == 'C':
            self.resultado.text= ''
        else:
            if current and (
                self.last_was_operator and button_text in self.operadores):
                return
            elif current=='' and button_text in self.operadores:
                return
            else:
                novo_text= current + button_text
                self.resultado.text = novo_text
        self.last_button= button_text
        self.last_was_operator= self.last_button in self.operadores

    def on_resultado(self,instance):
        texto = self.resultado.text
        if texto:
            solucao= str(eval(self.resultado.text))
            self.resultado.text = solucao


if __name__ == '__main__':
    app = Calculadora()
    app.run()
