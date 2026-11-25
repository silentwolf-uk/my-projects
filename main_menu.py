from game import *


    
class NewGame:
    def easy(self):
        self.frame.destroy()
        station = Game(self.master, 1, self)
    def medium(self):
        self.frame.destroy()
        station = Game(self.master, 2, self)
    def hard(self):
        self.frame.destroy()
        station = Game(self.master, 3, self)
    def back_to_main_menu(self):
        self.frame.destroy()
        menu = MainMenu(self.master)
        
    def __init__(self, master, father):
        self.master = master
        self.father = father
        #space left in case of any method that could empty master(window)
        self.frame = Frame(self.master, bg= "#ff00ff", relief= SUNKEN)
        self.bg = PhotoImage(file= "back.png")
        self.background = Label(self.frame, image=self.bg)
        self.background.place(x=0, y= 0)
        self.title = Label(self.frame, font= ("consolas", 50, "bold"), text= "NEW GAME", relief= "raised",bd=3, bg= "#afb5d8")
        self.title.grid(row= 0, column= 0, columnspan=2)
        self.easy = Button(self.frame, text= "Level 1", font= ("consolas",20), command= self.easy, pady=7, padx=7, bg= "green", width= 16)
        self.easy.grid(row= 1, column= 0, columnspan= 2, padx = 11, pady = 11)
        self.medium = Button(self.frame, text= "Level 2", font= ("consolas",20), command= self.medium, pady=7, padx=7, bg= "yellow", width= 16)
        self.medium.grid(row= 2, column= 0, columnspan= 2, padx = 11, pady = 11)
        self.hard = Button(self.frame, text= "Level 3", font= ("consolas",20), command= self.hard, pady=7, padx=7, bg= "red", width= 16)
        self.hard.grid(row= 3, column= 0, columnspan= 2, padx = 11, pady = 11)
        self.to_menu = Button(self.frame, text= "Main Menu", font= ("consolas",15), command= self.back_to_main_menu, background= "#4f34fd")
        self.to_menu.grid(row=4, column= 0, padx = 1, pady = 1)
        self.exit_game = Button(self.frame, text= "Quit Game", font= ("consolas",15), command= self.master.quit, background= "#a00c0c")
        self.exit_game.grid(row= 4, column= 1, padx = 1, pady = 1)
        self.frame.place(x= 0, y= 0)
        self.frame.update()
        self.master.update()
        y= self.master.winfo_height()/2 - self.frame.winfo_height()/2
        x= self.master.winfo_width()/2 - self.frame.winfo_width()/2
        self.frame.place_configure(x=x,y=y)

class HighScores:
    def easy_high_scores(self):
        easy = self.high_score[1][1]
        easy_label = LabelFrame(self.frame, bg= "green", bd= 5, relief= SUNKEN, text= "Easy High Scores", labelanchor= "n", font= ("consolas", 20))
        i = 1
        for high_score in easy:
            label = Label(easy_label, text= f"{i}.{high_score:^10}", font= ("consolas", 20), bg = "green")
            label.pack()
            i+=1
        easy_label.grid(row= 0, column= 1)

    def medium_high_scores(self):
        medium = self.high_score[1][2]
        medium_label = LabelFrame(self.frame, bg= "yellow", bd= 5, relief= SUNKEN, text= "Medium High Scores", labelanchor= "n", font= ("consolas", 20))
        i = 1
        for high_score in medium:
            label = Label(medium_label, text= f"{i}.{high_score:^10}", font= ("consolas", 20), bg = "yellow")
            label.pack()
            i+=1
        medium_label.grid(row= 1, column= 0)

    def hard_high_scores(self):
        hard = self.high_score[1][3]
        hard_label = LabelFrame(self.frame, bg= "red", bd= 5, relief= SUNKEN, text= "Hard High Scores", labelanchor= "n", font= ("consolas", 20))
        i = 1
        for high_score in hard:
            label = Label(hard_label, text= f"{i}.{high_score:^10}", font= ("consolas", 20), bg = "red")
            label.pack()
            i+=1
        hard_label.grid(row= 1, column= 1)

    def general_high_score(self):
        easy = self.high_score[1][1]
        medium = self.high_score[1][2]
        hard = self.high_score[1][3]
        all_scores = []
        for high_score in easy:
            all_scores.append([high_score, "easy"])
        for high_score in medium:
            all_scores.append([high_score, "medium"])
        for high_score in hard:
            all_scores.append([high_score, "hard"])
        all_scores.sort(key=lambda x: x[0], reverse=True)
        needed = all_scores[0:5]

        all_label = LabelFrame(self.frame, bg="orange", bd=5, relief=SUNKEN, text="High Scores", labelanchor="n", font=("consolas", 20))
        i = 1
        for high_score in needed:
            label = Label(all_label, text=f"{i}.{high_score[0]:^9} {high_score[1]:>6}", font=("consolas", 20), bg="orange")
            label.pack()
            i += 1
        all_label.grid(row=0, column=0)

    def __init__(self, master):
        self.master = master
        self.frame = Frame(self.master, bg= "black", bd= 8, relief= SUNKEN)
        with open("high_score.json", "r") as file:
            self.high_score = json.load(file)
        self.easy_high_scores()
        self.medium_high_scores()
        self.hard_high_scores()
        self.general_high_score()
        self.menu = Button(self.frame, text="Main Menu", command= self.back_to_main_menu)
        self.menu.grid(row= 2, column=0)
        self.quit = Button(self.frame, text= "Quit Game", command= self.quit_game)
        self.quit.grid(row= 2, column=1)
        self.frame.place(x= 0, y= 0)
        self.frame.update()
        self.master.update()
        y= self.master.winfo_height()/2 - self.frame.winfo_height()/2
        x= self.master.winfo_width()/2 - self.frame.winfo_width()/2
        self.frame.place_configure(x=x,y=y)

    def back_to_main_menu(self):
        self.frame.destroy()
        menu = MainMenu(self.master)
    def quit_game(self):
        self.master.quit()

class About:
    def __init__(self,master):
        self.master = master
        body = "This is a game of 2048 created by Danison \nUkeme-Obong Umoh using Python, Tkinter, Random, \nand Json packages\n\nSimply start the game by clicking new game in \nmain menu and then choosing a level\n\nYou can view high scores in the high scores menu\n\nsee help for more information about the gameplay\n\nversion: v1.000.00.0\nall rights reserved c"
        self.text = Label(self.master, text= body, font= ("consolas",20), anchor= "w", justify= LEFT)
        self.text.pack()
        self.button = Button(self.master, text= "⌂", font= ("consolas", 20), command= self.menu)
        self.master.update()
        self.button.place(x= self.master.winfo_width() - 40, y= 0)
    def menu(self):
        self.text.destroy()
        self.button.destroy()
        menu = MainMenu(self.master)

class Help:
    def __init__(self, master):
        self.master = master
        body = "The game is played by using the arrow keys or\nw,a,s,d or the buttons on the screen to move the \ntiles When two tiles with the same number touch, \nthey merge into one!\n\nThe goal of the game is to create a tile with the \nnumber 8192 and defeat your high score!\n\nlevel 1 has 1 field, level 2 has 2 fields, and\nlevel 3 has 3 fields\nThe game is over when there are no more valid           \nmoves left\nwhile controlling more than one field, all the \nfields must be able to move in the given direction\n\nYou can view high scores in the high scores menu\n\nsee about for some information about the game\n\nall rights reserved c"
        self.text = Label(self.master, text= body, font= ("consolas",20), anchor= "w", justify= LEFT)
        self.text.pack()
        self.button = Button(self.master, text= "⌂", font= ("consolas", 20), command= self.menu)
        self.master.update()
        self.button.place(x= self.master.winfo_width() - 40, y= 0)
    def menu(self):
        self.text.destroy()
        self.button.destroy()
        menu = MainMenu(self.master)

class MainMenu:
    def new_game(self):
        pop = NewGame(self.master, self.frame)
        self.frame.destroy()

    def access_high_scores(self):
        high_scores = HighScores(self.master)
        self.frame.destroy()

    def about(self):
        about = About(self.master)
        self.frame.destroy()


    def help(self):
        help = Help(self.master)
        self.frame.destroy()

    def quit_game(self):
        self.master.quit()

    def __init__(self, master):
        self.master = master
        #space left in case of any method that could empty master(window)
        self.frame = Frame(master, background="#b81111", relief= SUNKEN)
        self.bg = PhotoImage(file= "back.png")
        self.background = Label(self.frame, image=self.bg)
        self.background.place(x=0, y= 0)
        self.title = Label(self.frame, font= ("consolas", 50, "bold"), text= "Main Menu", relief= "raised",bd=3, bg= "#afb5d8")
        self.title.grid(row= 0, column= 0)
        self.new_game = Button(self.frame, text= "New Game", font= ("consolas", 20), pady= 7, padx= 7, command = self.new_game, width= 15, background= "#1ea00c")
        self.new_game.grid(row=2, column=0, padx=11, pady=11)
        self.high_score = Button(self.frame, text= "High Scores", font= ("consolas", 20), padx=7, pady=7, command= self.access_high_scores, width= 15, background= "#78595d")
        self.high_score.grid(row=3, column=0, padx=11, pady=11)
        self.abouts = Button(self.frame, text= "About", font= ("consolas", 20), padx=7, pady=7, command= self.about, width= 15, background= "#467356")
        self.abouts.grid(row=4, column=0, padx=11, pady=11)
        self.help = Button(self.frame, text= "Help", font= ("consolas", 20), padx=7, pady=7, command= self.help, width= 15, background= "#342134")
        self.help.grid(row=5, column=0, padx=11, pady=11)
        self.quits = Button(self.frame, text= "Quit Game", font= ("consolas", 20), padx=7, pady=7, command= self.quit_game, width= 15, background= "#a00c0c")
        self.quits.grid(row=6, column=0, padx=11, pady=11)
        self.frame.place(x= 0, y= 0)
        self.frame.update()
        self.master.update()
        y= self.master.winfo_height()/2 - self.frame.winfo_height()/2
        x= self.master.winfo_width()/2 - self.frame.winfo_width()/2
        self.frame.place_configure(x=x,y=y)