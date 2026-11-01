from main_menu import *

windows = Tk()
windows.title("2048 game")
windows.configure(background= "black")
windows.resizable(width= False, height= False)

start = MainMenu(windows)

windows.mainloop()

