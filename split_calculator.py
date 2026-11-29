
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

Window.clearcolor = get_color_from_hex("#202124")


class SplitCalculator(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        # Title
        title = Label(
            text="SPLIT CALCULATOR",
            font_size=24,
            bold=True,
            color="white",
            size_hint=(1, 0.18)
        )
        layout.add_widget(title)

        # Total money
        layout.add_widget(Label(
            text="कुल पैसे डालें:",
            font_size=18,
            color="white",
            size_hint=(1, 0.12)
        ))

        self.total_entry = TextInput(
            hint_text="जैसे 1000",
            multiline=False,
            input_filter="float",
            font_size=22,
            halign="center",
            size_hint=(1, 0.15)
        )
        layout.add_widget(self.total_entry)

        # Number of people
        layout.add_widget(Label(
            text="कितने लोग हैं?",
            font_size=18,
            color="white",
            size_hint=(1, 0.12)
        ))

        self.people_entry = TextInput(
            hint_text="जैसे 5",
            multiline=False,
            input_filter="int",
            font_size=22,
            halign="center",
            size_hint=(1, 0.15)
        )
        layout.add_widget(self.people_entry)

        # Calculate button
        calculate_button = Button(
            text="CALCULATE",
            font_size=20,
            bold=True,
            background_normal="",
            background_color=get_color_from_hex("#34A853"),
            color="white",
            size_hint=(1, 0.15)
        )
        calculate_button.bind(
            on_press=self.calculate
        )
        layout.add_widget(calculate_button)

        # Result
        self.result_label = Label(
            text="",
            font_size=20,
            bold=True,
            color=get_color_from_hex("#34A853"),
            size_hint=(1, 0.18)
        )
        layout.add_widget(self.result_label)

        return layout

    def calculate(self, instance):
        try:
            total = float(self.total_entry.text)
            people = int(self.people_entry.text)

            if total < 0:
                self.result_label.text = (
                    "पैसे 0 से कम नहीं हो सकते"
                )
                return

            if people <= 0:
                self.result_label.text = (
                    "लोगों की संख्या 0 से ज्यादा होनी चाहिए"
                )
                return

            share = total / people

            self.result_label.text = (
                f"हर व्यक्ति देगा: ₹{share:.2f}"
            )

        except ValueError:
            self.result_label.text = (
                "कृपया सही नंबर डालें"
            )


if __name__ == "__main__":
    SplitCalculator().run()
    