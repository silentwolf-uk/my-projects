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
        self.frame = LabelFrame(master, text= "New Game",labelanchor= "n", font= ("consolas", 35), bg= "#ff00ff", bd= 8, relief= SUNKEN)
        self.easy = Button(self.frame, text= "Level 1", font= ("consolas",20), command= self.easy, pady=7, padx=7, bg= "green")
        self.easy.grid(row= 0, column= 0, columnspan= 2)
        self.medium = Button(self.frame, text= "Level 2", font= ("consolas",20), command= self.medium, pady=7, padx=7, bg= "yellow")
        self.medium.grid(row= 1, column= 0, columnspan= 2)
        self.hard = Button(self.frame, text= "Level 3", font= ("consolas",20), command= self.hard, pady=7, padx=7, bg= "red")
        self.hard.grid(row= 2, column= 0, columnspan= 2)
        self.to_menu = Button(self.frame, text= "Main Menu", font= ("consolas",15), command= self.back_to_main_menu)
        self.to_menu.grid(row=3, column= 0)
        self.exit_game = Button(self.frame, text= "Quit Game", font= ("consolas",15), command= quit)
        self.exit_game.grid(row= 3, column= 1)
        self.frame.pack()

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

        all_label = LabelFrame(self.frame, bg="orange", bd=5, relief=SUNKEN, text="High Scores",
                                labelanchor="n", font=("consolas", 20))
        i = 1
        for high_score in needed:
            label = Label(all_label, text=f"{i}.{high_score[0]:^9} {high_score[1]:>6}", font=("consolas", 20), bg="orange")
            label.pack()
            i += 1
        all_label.grid(row=0, column=0)

    def __init__(self, master):
        self.master = master
        self.frame = Frame(self.master, bg= "black", bd= 8, relief= SUNKEN)
        self.frame.pack()
        with open("high_score.json", "r") as file:
            data = json.load(file)
        self.high_score = data
        self.easy_high_scores()
        self.medium_high_scores()
        self.hard_high_scores()
        self.general_high_score()
        self.menu = Button(self.frame, text="Main Menu", command= self.back_to_main_menu)
        self.menu.grid(row= 2, column=0)
        self.quit = Button(self.frame, text= "Quit Game", command= self.quit_game)
        self.quit.grid(row= 2, column=1)

    def back_to_main_menu(self):
        self.frame.destroy()
        menu = MainMenu(self.master)
    @staticmethod
    def quit_game():
        quit()

class About:
    def __init__(self,master):
        self.master = master
        body = "This is a game of 2048 created \nby Danison Ukeme-Obong Umoh\n\nsimply start the game by clicking\nnew game in main menu and then \nchoosing a level\n\nall rights reserved c"
        text = Label(self.master, text= body, font= ("consolas",20))
        text.pack()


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

    def __init__(self, master):
        self.master = master
        #space left in case of any method that could empty master(window)
        self.frame = LabelFrame(master, text= "Main Menu",labelanchor= "n", font= ("consolas", 30), bg= "white", bd= 8, relief= SUNKEN)
        self.new_game = Button(self.frame, text= "New Game", font= ("consolas", 20), pady= 7, padx= 7, command = self.new_game)
        self.new_game.grid(row=1, column=0)
        self.high_score = Button(self.frame, text= "High Scores", font= ("consolas", 20), padx=7, pady=7, command= self.access_high_scores)
        self.high_score.grid(row=2, column=0)
        self.abouts = Button(self.frame, text= "About", font= ("consolas", 20), padx=7, pady=7, command= self.about)
        self.abouts.grid(row=3, column=0)
        self.frame.pack()
