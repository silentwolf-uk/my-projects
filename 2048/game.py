from tkinter import *
from random import choice
import json
import main_menu
from tkinter import messagebox


class Box:
    numbers = [2, 4]
    rows = [0, 1, 2, 3]
    cols = [0, 1, 2, 3]
    colors = {"2": "#FFFFFF", "4": "#FFFFAA", "8": "#FFF777", "16": "#FFF555", "32": "orange", "64": "orange", "128": "yellow", "256": "yellow", "512": "yellow", "1024": "brown", "2048": "brown", "4096": "pink", "8192": "pink"}
    def color_picker(self):
        for key, value in self.colors.items():
            if key == str(self.number):
                return value
        else: return "white"

    def __init__(self, master, number, cood):
        self.master = master
        self.number = number
        self.adding = True
        self.color = self.color_picker()
        self.row, self.col = cood[0], cood[1]
        self.box = Label(self.master.game, text=f"{self.number}", font=("Consolas", 20), bg= self.color, height=2, width=5)
        self.box.grid(row= self.row, column= self.col)
        self.master.grid[f"{self.row},{self.col}"] = self
        self.master.get_free_spaces()
        self.master.boxes.append(self)
    @classmethod
    def form_box(cls, master, cood):
        number = choice([2,4])
        return cls(master, number, cood)

    def delete(self):
        self.box.destroy()
        self.master.boxes.remove(self)
        self.master.grid[f"{self.row},{self.col}"] = ""
        self.master.get_free_spaces()

    def __add__(self, other, master):
        if self.adding and other.adding:
            number = self.number + other.number
            row = other.row
            col = other.col
            self.delete()
            other.delete()
            coods = [row, col]
            box = Box(master, number, coods)
            box.adding = False
            self.master.father.score += number
            self.master.father.game_label.configure(text=f"Score: {self.master.father.score}")

    def check_for_move(self):
        row = self.row
        col = self.col
        rows = [row+1,row-1]
        cols = [col+1,col-1]
        for row in rows:
            if 4 > row >= 0:
                other = self.master.grid[f"{row},{self.col}"]
                if other.number == self.number:
                    return True
        for col in cols:
            if 4 > col >= 0:
                other = self.master.grid[f"{self.row},{col}"]
                if other.number == self.number:
                    return True
        else: return False

    def left_move(self):
        col = self.col-1
        if 4 > col >= 0:
            other = self.master.grid[f"{self.row},{col}"]
            if other == "":
                return True
            elif other.number == self.number:
                return True
        return False
    def right_move(self):
        col = self.col + 1
        if 4 > col >= 0:
            other = self.master.grid[f"{self.row},{col}"]
            if other == "":
                return True
            elif other.number == self.number:
                return True
        return False
    def up_move(self):
        row = self.row - 1
        if 4 > row >= 0:
            other = self.master.grid[f"{row},{self.col}"]
            if other == "":
                return True
            elif other.number == self.number:
                return True
        return False
    def down_move(self):
        row = self.row + 1
        if 4 > row >= 0:
            other = self.master.grid[f"{row},{self.col}"]
            if other == "":
                return True
            elif other.number == self.number:
                return True
        return False
    def move_up(self):
        row = self.row
        row -= 1
        if row >= 0:
            if [row,self.col] in self.master.free_spaces:
                self.master.grid[f"{self.row},{self.col}"] = ""
                self.box.grid_configure(row= row, column= self.col)
                self.master.grid[f"{row},{self.col}"] = self
                self.row = row
                self.master.get_free_spaces()
                self.move_up()
            elif [row,self.col] not in self.master.free_spaces:
                other = self.master.grid[f"{row},{self.col}"]
                if self.number == other.number:
                    self.__add__(other, self.master)
    def move_down(self):
        row = self.row
        row += 1
        if row < 4:
            if [row,self.col] in self.master.free_spaces:
                self.master.grid[f"{self.row},{self.col}"] = ""
                self.box.grid_configure(row= row, column= self.col)
                self.master.grid[f"{row},{self.col}"] = self
                self.row = row
                self.master.get_free_spaces()
                self.move_down()
            elif [row,self.col] not in self.master.free_spaces:
                other = self.master.grid[f"{row},{self.col}"]
                if self.number == other.number:
                    self.__add__(other, self.master)
    def move_left(self):
        col = self.col
        col -= 1
        if col >= 0:
            if [self.row,col] in self.master.free_spaces:
                self.master.grid[f"{self.row},{self.col}"] = ""
                self.box.grid_configure(row= self.row, column= col)
                self.master.grid[f"{self.row},{col}"] = self
                self.col = col
                self.master.get_free_spaces()
                self.move_left()
            elif [self.row,col] not in self.master.free_spaces:
                other = self.master.grid[f"{self.row},{col}"]
                if self.number == other.number:
                    self.__add__(other, self.master)
    def move_right(self):
        col = self.col
        col += 1
        if col < 4:
            if [self.row,col] in self.master.free_spaces:
                self.master.grid[f"{self.row},{self.col}"] = ""
                self.box.grid_configure(row= self.row, column= col)
                self.master.grid[f"{self.row},{col}"] = self
                self.col = col
                self.master.free_spaces = [[int(key[0]),int(key[2])] for key, value in self.master.grid.items() if value == ""]
                self.move_right()
            elif [self.row,col] not in self.master.free_spaces:
                other = self.master.grid[f"{self.row},{col}"]
                if self.number == other.number:
                    self.__add__(other,self.master)

class Field:
    def get_free_spaces(self):
        self.free_spaces = []
        for key, value in self.grid.items():
            if value == "":
                self.free_spaces.append([int(key[0]),int(key[2])])
    def fill_free_spaces(self):
        for item in self.free_spaces:
            row, col = item[0], item[1]
            free = Label(self.game, font=("Consolas", 21), bg="#000222", height=2, width=5)
            free.grid(row=row, column=col)

    def __init__(self, master, position, father):
        self.status = True
        self.father = father
        self.boxes = []
        self.position = position
        self.grid = {"0,0": "", "0,1": "", "0,2": "", "0,3": "",
                     "1,0": "", "1,1": "", "1,2": "", "1,3": "",
                     "2,0": "", "2,1": "", "2,2": "", "2,3": "",
                     "3,0": "", "3,1": "", "3,2": "", "3,3": ""}
        self.free_spaces = []
        self.get_free_spaces()
        self.master = master
        self.game = Frame(self.master, height=400, width=400, bg="#000222",bd= 5, relief=SUNKEN)
        self.fill_free_spaces()
        box = Box.form_box(self, choice(self.free_spaces))
        self.game.grid(row=0, column=self.position)

    def game_over(self):
        if len(self.boxes) == 16:
            for value in self.boxes:
                status = value.check_for_move()
                if status:
                    return False
            else:
                return True
        elif len(self.boxes) < 16 : return False
        else: return False
    def up_move(self):
        for box in self.boxes:
            if box.up_move():
                return True
        return False
    def down_move(self):
        for box in self.boxes:
            if box.down_move():
                return True
        return False
    def left_move(self):
        for box in self.boxes:
            if box.left_move():
                return True
        return False
    def right_move(self):
        for box in self.boxes:
            if box.right_move():
                return True
        return False


    def move_up(self):
        if self.up_move():
            for value in self.grid.values():
                if type(value) == Box:
                    value.move_up()
            for box in self.boxes:
                box.adding = True
            box = Box.form_box(self, choice(self.free_spaces))
            if self.father.score > self.father.high_score:
                self.father.high_score = self.father.score
                self.father.high_score_label.configure(text=f"High Score: {self.father.high_score}")

    def move_down(self):
        if self.down_move():
            values = []
            for tile in self.grid.values():
                values.insert(0, tile)
            for value in values:
                if type(value) == Box:
                    value.move_down()
            for box in self.boxes:
                box.adding = True
            box = Box.form_box(self, choice(self.free_spaces))
            if self.father.score > self.father.high_score:
                self.father.high_score = self.father.score
                self.father.high_score_label.configure(text=f"High Score: {self.father.high_score}")

    def move_left(self):
        if self.left_move():
            initial_values = []
            for tile in self.grid.values():
                initial_values.append(tile)
            for i in [0, 1, 2, 3]:
                values = initial_values[i::4]
                for value in values:
                    if type(value) == Box:
                        value.move_left()
            for box in self.boxes:
                box.adding = True
            box = Box.form_box(self, choice(self.free_spaces))
            if self.father.score > self.father.high_score:
                self.father.high_score = self.father.score
                self.father.high_score_label.configure(text=f"High Score: {self.father.high_score}")

    def move_right(self):
        if self.right_move():
            initial_values = []
            for tile in self.grid.values():
                initial_values.append(tile)
            for i in [3,2,1,0]:
                values = initial_values[i::4]
                for value in values:
                    if type(value) == Box:
                        value.move_right()
            for box in self.boxes:
                box.adding = True
            box = Box.form_box(self, choice(self.free_spaces))
            if self.father.score > self.father.high_score:
                self.father.high_score = self.father.score
                self.father.high_score_label.configure(text=f"High Score: {self.father.high_score}")
            self.status = self.game_over()


class Game:
    def __init__(self, master, level, father):
        self.master = master
        self.father = father
        self.level = level if 0 < level < 4 else 1
        if self.level == 1:
            self.difficulty = "easy"
        else:
            self.difficulty = "medium" if self.level == 2 else "hard"
        self.fields = []
        self.list_of_keys = []
        self.score = 0
        try:
            with open ("high_score.json","r") as file:
                self.init_high_score = json.load(file)
                self.high_score = int(self.init_high_score[0][self.level])
                self.list_of_high_scores = self.init_high_score[1][self.level]
        except Exception as e:
            self.init_high_score = [[0,0,0,0],[[],[0],[0],[0]]]
            self.high_score = int(self.init_high_score[0][self.level])
            self.list_of_high_scores = self.init_high_score[1][self.level]

        
        self.game_label = Label(self.master, text=f"Score: {self.score}", font=("Consolas", 30), height=1, width=50)
        self.game_label.pack()

        self.major_frame = Frame(self.master,bd = 10, relief = SUNKEN)
        for i in range(self.level):
            field = Field(self.major_frame, i, self)
            self.fields.append(field)
        self.major_frame.pack()

        self.keys = Frame(self.master, bg="black")
        up_key = Button(self.keys, text="up", font=("consolas", 20), width=7, command = self.moved_up)
        up_key.grid(row=0, column=1)
        self.list_of_keys.append(up_key)
        down_key = Button(self.keys, text="down", font=("consolas", 20), width=7, command = self.moved_down)
        down_key.grid(row=1, column=1)
        self.list_of_keys.append(down_key)
        left_key = Button(self.keys, text="left", font=("consolas", 20), width=7, command = self.moved_left)
        left_key.grid(row=1, column=0)
        self.list_of_keys.append(left_key)
        right_key = Button(self.keys, text="right", font=("consolas", 20), width=7, command = self.moved_right)
        right_key.grid(row=1, column=2)
        self.list_of_keys.append(right_key)
        self.keys.pack()

        def move_up(event):
            self.moved_up()

        def move_down(event):
            self.moved_down()

        def move_left(event):
            self.moved_left()

        def move_right(event):
            self.moved_right()

        self.master.bind("<Up>", move_up)
        self.master.bind("<Down>", move_down)
        self.master.bind("<Left>", move_left)
        self.master.bind("<Right>", move_right)
        self.master.bind("w", move_up)
        self.master.bind("s", move_down)
        self.master.bind("a", move_left)
        self.master.bind("d", move_right)

        self.high_score_label = Label(self.master,text= f"High Score: {self.high_score}", font=("consolas", 30), width= 50)
        self.high_score_label.pack()

        self.end_game = Frame(self.master)
        main_menu = Button(self.end_game, text = "Main Menu", font= ("consolas",15), command= self.menu)
        main_menu.grid(row= 0, column= 0)
        quit = Button(self.end_game, text = "Quit", font= ("consolas",15), command= self.quit)
        quit.grid(row= 0, column= 1)
        self.end_game.pack()



    def moved_up(self):
        up_move = [True for field in self.fields if field.up_move() == True]
        if len(up_move) == self.level:
            for field in self.fields:
                field.move_up()
                if self.score > self.high_score:
                    self.high_score = self.score
                    self.high_score_label.configure(text=f"High Score: {self.high_score}")
        self.check_over()
    def moved_down(self):
        down_move = [True for field in self.fields if field.down_move() == True]
        if len(down_move) == self.level:
            for field in self.fields:
                field.move_down()
                if self.score > self.high_score:
                    self.high_score = self.score
                    self.high_score_label.configure(text=f"High Score: {self.high_score}")
        self.check_over()
    def moved_left(self):
        left_move = [True for field in self.fields if field.left_move() == True]
        if len(left_move) == self.level:
            for field in self.fields:
                field.move_left()
                if self.score > self.high_score:
                    self.high_score = self.score
                    self.high_score_label.configure(text=f"High Score: {self.high_score}")
        self.check_over()
    def moved_right(self):
        right_move = [True for field in self.fields if field.right_move() == True]
        if len(right_move) == self.level:
            for field in self.fields:
                field.move_right()
                if field.game_over():
                    break
                if self.score > self.high_score:
                    self.high_score = self.score
                    self.high_score_label.configure(text=f"High Score: {self.high_score}")
        self.check_over()

    def menu(self):
        self.high_score_label.destroy()
        self.game_label.destroy()
        self.major_frame.destroy()
        self.keys.destroy()
        self.end_game.destroy()
        menu = main_menu.MainMenu(self.master)
    def quit(self):
        self.master.quit()
    def check_over(self):
        up_move = [True for field in self.fields if field.up_move() == True]
        down_move = [True for field in self.fields if field.down_move() == True]
        left_move = [True for field in self.fields if field.left_move() == True]
        right_move = [True for field in self.fields if field.right_move() == True]
        if len(up_move) < self.level and len(down_move) < self.level and len(left_move) < self.level and len(right_move) < self.level:
            self.game_over()
    def game_over(self):
        self.game_label.config(text=f"Game over, end score: {self.score}")
        for key in self.list_of_keys:
            key.config(state=DISABLED)
        self.master.unbind("<Up>")
        self.master.unbind("<Down>")
        self.master.unbind("<Left>")
        self.master.unbind("<Right>")
        self.master.unbind("w")
        self.master.unbind("s")
        self.master.unbind("a")
        self.master.unbind("d")
        try:
            with open("high_score.json", "w") as file:
                data = self.init_high_score
                length = len(self.list_of_high_scores)
                if length != 0:
                    if self.score > self.list_of_high_scores[length - 1]:
                        if length >= 5:
                            unused = self.list_of_high_scores.pop(4)
                        self.list_of_high_scores.append(self.score)
                        self.list_of_high_scores.sort()
                        self.list_of_high_scores.reverse()
                data[0][self.level] = self.high_score
                data[1][self.level] = self.list_of_high_scores
                json.dump(data, file, indent=4)
        except Exception as e:
            messagebox.showerror(title="Saving Error", message="Encoutered an error while trying to save high score.")
