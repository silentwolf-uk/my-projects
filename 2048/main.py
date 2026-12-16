from main_menu import *

windows = Tk()
windows.title("2048 game")
windows.geometry("1400x680")
windows.configure(background= "black")
background = PhotoImage(file= "background.png")
back_ground = Label(windows, image=background, bd= 20)
back_ground.place(x=0, y=0)
icon = PhotoImage(file= "in_app_icon.png")
windows.iconphoto(True, icon)

start = MainMenu(windows)

windows.mainloop()

