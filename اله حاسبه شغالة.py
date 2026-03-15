from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.text import LabelBase
from kivy.resources import resource_add_path
from kivy.core.window import Window

import arabic_reshaper
from bidi.algorithm import get_display


# ==============================
# إصلاح عرض النص العربي
# ==============================

def fix_arabic(text):
    reshaped = arabic_reshaper.reshape(text)
    return get_display(reshaped)


# ==============================
# تحويل الأرقام
# ==============================

ARABIC_DIGITS = '٠١٢٣٤٥٦٧٨٩'
WESTERN_DIGITS = '0123456789'

def arabic_to_western(text):
    table = str.maketrans(ARABIC_DIGITS, WESTERN_DIGITS)
    return text.translate(table)

def western_to_arabic(text):
    table = str.maketrans(WESTERN_DIGITS, ARABIC_DIGITS)
    return text.translate(table)


# ==============================
# إعداد الخط
# ==============================

resource_add_path('/storage/emulated/0/10. صلاة الكسوف/')

try:
    LabelBase.register(
        name='ArabicFont',
        fn_regular='NotoNaskhArabic-VariableFont_wght.ttf'
    )
    FONT_NAME = "ArabicFont"
except:
    FONT_NAME = "Roboto"


# ==============================

Window.clearcolor = (0.95, 0.95, 0.95, 1)


class CalculatorApp(App):

    def build(self):

        self.expression = ""

        main_layout = BoxLayout(
            orientation='vertical',
            padding=10,
            spacing=10
        )

        # شاشة العرض
        self.display = TextInput(
            text='',
            font_size=50,
            readonly=True,
            multiline=False,
            halign='right',
            font_name=FONT_NAME,
            background_color=[1,1,1,1],
            foreground_color=[0,0,0,1],
            size_hint=(1,0.25)
        )

        main_layout.add_widget(self.display)

        # شبكة الأزرار
        buttons_layout = GridLayout(
            cols=4,
            spacing=6,
            size_hint=(1,0.75)
        )

        buttons = [
            'مسح','÷','×','←',
            '٧','٨','٩','-',
            '٤','٥','٦','+',
            '١','٢','٣','=',
            '٠','.','00','حسم'
        ]

        for text in buttons:

            btn = Button(
                text=fix_arabic(text),
                font_size=32,
                font_name=FONT_NAME,
                background_normal='',
                background_color=self.get_color(text),
                color=[1,1,1,1]
            )

            # حفظ النص الحقيقي
            btn.real_text = text

            btn.bind(on_press=self.on_button)

            buttons_layout.add_widget(btn)

        main_layout.add_widget(buttons_layout)

        return main_layout


    # ==============================

    def get_color(self, text):

        if text in {'÷','×','-','+','='}:
            return [0.1,0.6,0.9,1]

        if text in {'مسح','←','حسم'}:
            return [0.85,0.25,0.25,1]

        return [0.25,0.25,0.25,1]


    # ==============================

    def on_button(self, instance):

        text = instance.real_text

        if text == 'مسح':
            self.expression = ""

        elif text == '←':
            self.expression = self.expression[:-1]

        elif text in ('=','حسم'):

            try:

                exp = self.expression
                exp = exp.replace('÷','/')
                exp = exp.replace('×','*')

                exp = arabic_to_western(exp)

                result = str(eval(exp))

                self.expression = western_to_arabic(result)

            except:
                self.expression = "خطأ"

        else:
            self.expression += text

        self.update_display()


    # ==============================

    def update_display(self):

        self.display.text = fix_arabic(self.expression)


if __name__ == "__main__":
    CalculatorApp().run()