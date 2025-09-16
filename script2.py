from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout

class script2(Screen):
    def __init__(self, **kwargs):
        super(script2, self).__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        btn1 = Button(text='Go to Page 1', on_press=self.go_to_page1, background_color=(0.2, 0.6, 1, 1))
        btn2 = Button(text='Go to Page 2', background_color=(0.2, 0.6, 1, 1))
        btn3 = Button(text='Go to Page 3', on_press=self.go_to_page3, background_color=(0.2, 0.6, 1, 1))
        
        layout.add_widget(btn1)
        layout.add_widget(btn2)
        layout.add_widget(btn3)
        self.add_widget(layout)
    
    def go_to_page1(self, instance):
        self.manager.current = 'page1'
    
    def go_to_page3(self, instance):
        self.manager.current = 'page3'