from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window

Window.clearcolor = (0/255, 201/255, 255/255, 1)
Window.title = "Конвертер"

class MyApp(App):

    def __init__(self):
        super().__init__()
        self.label = Label(text='Конвертер мили - километры', font_size=20)
        self.result = Label(text='Результат', font_size=30)
        self.input_data0 = TextInput(hint_text='Мили', multiline=False)
        self.input_data0.bind(text=self.on_text)

    def on_text(self, *args):

        if self.input_data0.text.isnumeric():
            mil = int(self.input_data0.text)
            self.result.text = str(mil * 1.60934) + ' км'

    def build(self):
        box = BoxLayout(orientation='vertical', padding = [20, 20, 20, 20])
        box.add_widget(self.label)
        box.add_widget(self.input_data0)
        box.add_widget(self.result)

        return box

if __name__ == '__main__':
    print(datetime.now().date())
    print(calculate_salary())
    print(get_employees())
    MyApp().run() # запуск приложения на киви (по желанию выбрал этот пакет)
