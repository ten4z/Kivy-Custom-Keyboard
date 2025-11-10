from kivy.app import App
from kivy.uix.textinput import TextInput
from kivy.lang.builder import Builder
from kivy.properties import ObjectProperty, NumericProperty, ListProperty
from kivy.uix.button import Button
from kivy.uix.screenmanager import Screen, ScreenManager

Builder.load_file("gui.kv")

class ScManager(ScreenManager):
	pass

class Sc_Text(Screen):
	ob_txt = ObjectProperty(None)
	view_txt = ObjectProperty(None)
	
	
class TxtEditor(TextInput):
	txt_cursor = NumericProperty(0)
	def on_text(self, instance, value):
		self.txt_cursor = self.cursor[0]

class MyTextInput(TextInput):
	def on_text(instance, value):
		pass		

class BtnBackspace(Button):
	pass

class BtnSpace(Button):
	def __init__(self, **kwargs):
		super().__init__(**kwargs)
		self.current_app = App.get_running_app()
	
	def substituirTexto(self, texto):
		txtObj = self.current_app.root.get_screen("sc_txt").ob_txt		
		textpattern= ",'[] "
		for txt in textpattern:
			if txt in texto:							
				texto  = texto.replace(txt, "")
		txtObj.text = texto
		return texto

	def adicionarEspaco(self, texto):
		txtObj = self.current_app.root.get_screen("sc_txt").ob_txt
		textpattern= "#"
		for txt in textpattern:
			if txt in texto:
				texto  = texto.replace(txt, " ")
		txtObj.text = texto
		return texto

	def reformularTexto(self):
		txt = self.current_app.root.get_screen("sc_txt").ob_txt
		view_txt = self.current_app.root.get_screen("sc_txt").view_txt
		txt.text += "#"
		self.list_txt = list(txt.text[:-1])
		self.list_txt.insert(txt.txt_cursor, "#")
		self.tmp_txt = self.substituirTexto(str(self.list_txt))
		view_txt.text = self.adicionarEspaco(self.tmp_txt)
		txt.text = self.tmp_txt
		self.tmp_txt = ""

	def on_press(self):
		self.reformularTexto()
		
class BtnAction(Button):
	list_txt = ListProperty([])
	def __init__(self, **kwargs):
		super().__init__(**kwargs)
		self.current_app = App.get_running_app()

	def substituirTexto(self, texto):
		txtObj = self.current_app.root.get_screen("sc_txt").ob_txt		
		textpattern= ",'[] "
		for txt in textpattern:
			if txt in texto:
				texto  = texto.replace(txt, "")
		txtObj.text = texto
		return texto

	def on_press(self):
		txt = self.current_app.root.get_screen("sc_txt").ob_txt
		view_txt = self.current_app.root.get_screen("sc_txt").view_txt
		txt.text += self.text
		self.list_txt = list(txt.text[:-1])
		self.list_txt.insert(txt.txt_cursor, self.text)
		view_txt.text = self.substituirTexto(str(self.list_txt))

class MyFunApp(App):
	def build(self):
		scm = ScManager()
		return scm

if __name__ == "__main__":
	MyFunApp().run()