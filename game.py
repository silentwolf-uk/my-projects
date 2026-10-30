from tkinter import *
from random import choice

class game:
    def __init__(self, master):
        self.master = master
        self.game_label()
        self.game_frame()
        self.key_frame()
        self.high_score_label()
    
    score = 0
    def game_label(self):
        game_label = Label(self.master, text=f"Score: {score}", font=("Consolas", 30), height=1, width=70)
        game_label.pack()
    
    def high_score_label(self):
        try:
            with open ("C:\\uk p\\pro\\my projects\\high_score", "r") as file:
                high_score = int(file.read())
        except ValueError:
            high_score = 0
        high_score_label = Label(self.master,text= f"High Score: {high_score}", font=("consolas", 30), width= 70)
        high_score_label.pack()

    def key_frame(self):
            list_of_keys = []
            def moved_up():
                field.move_up()
            def moved_down():
                field.move_down()
            def moved_left():
                field.move_left()
            def moved_right():
                field.move_right()
            keys = Frame(self.master, bg="black")
            up_key = Button(keys, text="up", font=("consolas", 20), width=7, command = moved_up)
            up_key.grid(row=0, column=1)
            list_of_keys.append(up_key)
            down_key = Button(keys, text="down", font=("consolas", 20), width=7, command = moved_down)
            down_key.grid(row=1, column=1)
            list_of_keys.append(down_key)
            left_key = Button(keys, text="left", font=("consolas", 20), width=7, command = moved_left)
            left_key.grid(row=1, column=0)
            list_of_keys.append(left_key)
            right_key = Button(keys, text="right", font=("consolas", 20), width=7, command = moved_right)
            right_key.grid(row=1, column=2)
            list_of_keys.append(right_key)
            keys.pack()

with open ("C:\\uk p\\pro\\my projects\\high_score", "w") as file:
    file.write(str(high_score)) 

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
        self.box = Label(self.master.game, text=f"{self.number}", font=("Consolas", 30), bg= self.color, height=2, width=5)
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
        global score, game_label
        if self.adding and other.adding:
            number = self.number + other.number
            row = other.row
            col = other.col
            self.delete()
            other.delete()
            coods = [row, col]
            box = Box(master, number, coods)
            box.adding = False
            score += number
            game_label.configure(text=f"Score: {score}")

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
            free = Label(self.game, font=("Consolas", 30), bg="#000222", height=2, width=5)
            free.grid(row=row, column=col)

    def __init__(self, master):
        self.status = True
        self.boxes = []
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
        self.game.pack()

    def game_over(self):
        if len(self.boxes) == 16:
            for value in self.boxes:
                status = value.check_for_move()
                if status:
                    return False
            else:
                with open("high_score", "w") as file:
                    file.write(str(high_score))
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
            global high_score
            if score > high_score:
                high_score = score
                high_score_label.configure(text= f"High Score: {high_score}")
            self.status = self.game_over()
            if self.status:
                global windows
                windows.unbind("<Up>")
                windows.unbind("<Down>")
                windows.unbind("<Left>")
                windows.unbind("<Right>")
                windows.unbind("w")
                windows.unbind("s")
                windows.unbind("a")
                windows.unbind("d")
                for key in list_of_keys:
                    key.config(state= DISABLED)
                game_label.config(text= f"Game over, end score: {score}")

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
            global high_score
            if score > high_score:
                high_score = score
                high_score_label.configure(text=f"High Score: {high_score}")
            self.status = self.game_over()
            if self.status == True:
                global windows
                windows.unbind("<Up>")
                windows.unbind("<Down>")
                windows.unbind("<Left>")
                windows.unbind("<Right>")
                windows.unbind("w")
                windows.unbind("s")
                windows.unbind("a")
                windows.unbind("d")
                for key in list_of_keys:
                    key.config(state= DISABLED)
                game_label.config(text= f"Game over, end score: {score}")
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
            global high_score
            if score > high_score:
                high_score = score
                high_score_label.configure(text=f"High Score: {high_score}")
            self.status = self.game_over()
            if self.status == True:
                global windows
                for key in list_of_keys:
                    key.config(state= DISABLED)
                windows.unbind("<Up>")
                windows.unbind("<Down>")
                windows.unbind("<Left>")
                windows.unbind("<Right>")
                windows.unbind("w")
                windows.unbind("s")
                windows.unbind("a")
                windows.unbind("d")
                game_label.config(text= f"Game over, end score: {score}")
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
            global high_score
            if score > high_score:
                high_score = score
                high_score_label.configure(text=f"High Score: {high_score}")
            self.status = self.game_over()
            if self.status == True:
                global windows
                windows.unbind("<Up>")
                windows.unbind("<Down>")
                windows.unbind("<Left>")
                windows.unbind("<Right>")
                windows.unbind("w")
                windows.unbind("s")
                windows.unbind("a")
                windows.unbind("d")
                for key in list_of_keys:
                    key.config(state= DISABLED)
                game_label.config(text= f"Game over, end score: {score}")

    field = Field(windows)

    def move_up(event):
        try:
            field.move_up()
        except Exception:
            pass
    def move_down(event):
        try:
            field.move_down()
        except Exception:
            pass
    def move_left(event):
        try:
            field.move_left()
        except Exception:
            pass
    def move_right(event):
        try:
            field.move_right()
        except Exception:
            pass

    windows.bind("<Up>", move_up)
    windows.bind("<Down>", move_down)
    windows.bind("<Left>", move_left)
    windows.bind("<Right>", move_right)
    windows.bind("w", move_up)
    windows.bind("s", move_down)
    windows.bind("a", move_left)
    windows.bind("d", move_right)
