from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty

MILES_TO_KILOMETRES_CONVERSION = 1.60934


class ConvertMilesKmApp(App):
    kilometres = StringProperty()

    def build(self):
        self.title = "Convert Miles to Kilometres"
        self.root = Builder.load_file("convert_miles_km.kv")
        self.kilometres = "Enter number of miles and press convert!"
        return self.root

    def handle_conversion(self, miles):
        try:
            self.kilometres = f"{float(miles) * MILES_TO_KILOMETRES_CONVERSION}km"
        except ValueError:
            self.kilometres = "Invalid mile input. Please try again."

    def handle_increment(self, value):
        try:
            miles = str(float(self.root.ids.input_miles.text) + value)
        except ValueError:
            miles = str(value)
        self.root.ids.input_miles.text = miles


ConvertMilesKmApp().run()
