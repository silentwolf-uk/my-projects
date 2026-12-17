from game_play import *

window = Tk()
window.title("Real Chess")
window.geometry("800x600+10+10")
window.configure(background="#F0D9B5")

class MainMenu:
    def __init__(self, master):
        self.master = master
        self.game = 0
        self.frame = Frame(window,relief=SUNKEN,borderwidth=5)
        new_game = Button(self.frame, bg="#ffaaff", text="New Game", command= self.init_game)
        new_game.grid(row=0, column=0, padx=5, pady=5)
        self.frame.place(relx=0.5,rely=0.5, anchor=CENTER)

    def init_game(self):
        self.frame.destroy()
        self.game = Game(self.master)


MainMenu(window)

window.mainloop()
