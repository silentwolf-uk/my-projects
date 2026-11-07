from main_menu import *

windows = Tk()
windows.title("2048 game")
icon = PhotoImage(file= "in_app_icon.png")
windows.iconphoto(True, icon)
windows.configure(background= "black")
windows.resizable(width= False, height= False)

start = MainMenu(windows)

windows.mainloop()

