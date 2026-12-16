from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class YonoSecurity(App):
    def build(self):
        self.results = []

        layout = BoxLayout(
            orientation='vertical',
            padding=20,
            spacing=12
        )

        layout.add_widget(Label(
            text='YONO SPIN ANALYZER',
            font_size=24
        ))

        self.info = Label(
            text='Previous Spin Results'
        )
        layout.add_widget(self.info)

        self.entry = TextInput(
            hint_text='Enter result',
            multiline=False
        )
        layout.add_widget(self.entry)

        btn = Button(text='Add Result')
        btn.bind(on_press=self.add_result)
        layout.add_widget(btn)

        self.output = Label(
            text='Waiting for results...'
        )
        layout.add_widget(self.output)

        return layout

    def add_result(self, instance):
        value = self.entry.text.strip()

        if not value:
            self.output.text = 'Enter a result first'
            return

        self.results.append(value)
        self.entry.text = ''

        self.output.text = (
            'Total recorded: ' + str(len(self.results)) +
            '\nRecent results: ' +
            ', '.join(self.results[-5:]) +
            '\nHistorical record only. No next-spin prediction.'
        )

YonoSecurity().run()
o

