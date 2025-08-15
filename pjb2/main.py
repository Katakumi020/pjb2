from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.properties import ObjectProperty
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from database import DataBase

class CreateAccountWindow(Screen):
    namee = ObjectProperty(None)
    email = ObjectProperty(None)
    password = ObjectProperty(None)

    def submit(self):
        if self.namee.text != "" and self.email.text != "" and \
           self.email.text.count("@") == 1 and self.email.text.count(".") > 0:
            if self.password.text != "":
                if db.add_user(self.namee.text, self.email.text, self.password.text):
                    self.reset()
                    sm.current = "login"
                else:
                    self.show_popup("Usuário existente", "Esse email já existe, vagabundo!!.")
            else:
                invalidForm()
        else:
            invalidForm()

    def login(self):
        self.reset()
        sm.current = "login"

    def reset(self):
        self.namee.text = ""
        self.email.text = ""
        self.password.text = ""

    def show_popup(self, title, message):
        pop = Popup(title=title,
                    content=Label(text=message),
                    size_hint=(None, None), size=(400, 400))
        pop.open()

class LoginWindow(Screen):
    email = ObjectProperty(None)
    password = ObjectProperty(None)

    def loginBtn(self):
        if db.validate(self.email.text, self.password.text):
            MainWindow.current = self.email.text
            self.reset()
            sm.current = "main"
        else:
            invalidLogin()

    def createBtn(self):
        self.reset()
        sm.current = "create"

    def reset(self):
        self.email.text = ""
        self.password.text = ""

class MainWindow(Screen):
    n = ObjectProperty(None)
    created = ObjectProperty(None)
    email = ObjectProperty(None)
    current = ""

    def logOut(self):
        sm.current = "login"

    def on_enter(self, *args):
        user = db.get_user(self.current)
        if user:
            self.n.text = "Account Name: " + user["name"]
            self.email.text = "Email: " + self.current
            self.created.text = "Created On: " + user["created"]
        else:
            self.n.text = ""
            self.email.text = ""
            self.created.text = ""

class WindowManager(ScreenManager):
    pass

def invalidLogin():
    pop = Popup(title='Invalid Login',
                content=Label(text='Usuário ou senha invalidadossss.'),
                size_hint=(None, None), size=(400, 400))
    pop.open()

def invalidForm():
    pop = Popup(title='Invalid Form',
                content=Label(text='por favor, preencha todos os requisitos com informações validas.'),
                size_hint=(None, None), size=(400, 400))
    pop.open()

kv = Builder.load_file("my.kv")

sm = WindowManager()
db = DataBase("users.txt")

screens = [
    LoginWindow(name="login"),
    CreateAccountWindow(name="create"),
    MainWindow(name="main")
]

for screen in screens:
    sm.add_widget(screen)

sm.current = "login"

class MyMainApp(App):
    def build(self):
        return sm

if __name__ == "__main__":
    MyMainApp().run()