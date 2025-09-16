from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

from script1 import Script1
# from script2 import Script2  # baad mai 
# from script3 import Script3  # baad mai


#main
class HomePage(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation="vertical", padding=20, spacing=20)

        layout.add_widget(Label(text="Main Menu", size_hint=(1, 0.2)))

        btn1 = Button(
            text="Data Cleaner",
            size_hint=(0.5, 0.1),        
            pos_hint={"center_x": 0.5}   
        )
        btn1.bind(on_press=lambda x: setattr(self.manager, "current", "page1"))
        layout.add_widget(btn1)

      

        self.add_widget(layout)


class NavigationApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(HomePage(name="home"))
        sm.add_widget(Script1(name="page1"))
        # sm.add_widget(Script2(name="page2"))
        # sm.add_widget(Script3(name="page3"))
        return sm


if __name__ == "__main__":
    NavigationApp().run()
