from tkinter import *


class Piece:
    def __init__(self, master, i, j):
        self.x = i
        self.y = j
        self.master= master

class WhitePiece(Piece):
    def __init__(self, master, i, j):
        super().__init__(master, i, j)
        self.color = "white"
class BlackPiece(Piece):
    def __init__(self, master, i, j):
        super().__init__(master, i, j)
        self.color = "black"
class WhitePawn(WhitePiece):
    def __init__(self, master, i, j):
        super().__init__(master, i, j)
        self.face = Label(self.master.frame, text="♟", font=("consolas", 30), fg=self.color,
                          bg="yellow" if dict(self.master.frames[self.x][self.y])["background"] == "yellow" else "brown",)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class WhiteRook(WhitePiece):
    def __init__(self, master, i, j):
        super().__init__(master, i, j)
        self.face = Label(self.master.frame, text="♜", font=("consolas", 30),
                          bg="yellow" if dict(self.master.frames[self.x][self.y])["background"] == "yellow" else "brown",
                          fg=self.color,)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class WhiteKnight(WhitePiece):
    def __init__(self, master, i, j):
        super().__init__(master, i, j)
        self.face = Label(self.master.frame, text="♞", font=("consolas", 30),
                          bg="yellow" if dict(self.master.frames[self.x][self.y])["background"] == "yellow" else "brown",
                          fg=self.color,)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class WhiteBishop(WhitePiece):
    def __init__(self, master, i, j):
        super().__init__(master, i, j)
        self.face = Label(self.master.frame, text="♝", font=("consolas", 30),
                          bg="yellow" if dict(self.master.frames[self.x][self.y])["background"] == "yellow" else "brown",
                          fg=self.color, )
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class WhiteQueen(WhitePiece):
    def __init__(self, master, i, j):
        super().__init__(master, i, j)
        self.face = Label(self.master.frame, text="♛", font=("consolas", 30),
                          bg="yellow" if dict(self.master.frames[self.x][self.y])["background"] == "yellow" else "brown",
                          fg=self.color,)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class WhiteKing(WhitePiece):
    def __init__(self, master, i, j):
        super().__init__(master, i, j)
        self.face = Label(self.master.frame, text="♚", font=("consolas", 30),
                          bg="yellow" if dict(self.master.frames[self.x][self.y])["background"] == "yellow" else "brown",
                          fg=self.color,)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class BlackPawn(BlackPiece):
    def __init__(self, master, i, j):
        super().__init__(master, i, j)
        self.face = Label(self.master.frame, text="♟", font=("consolas", 30),
                          bg="yellow" if dict(self.master.frames[self.x][self.y])["background"] == "yellow" else "brown",
                          fg=self.color,)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class BlackRook(BlackPiece):
    def __init__(self, master, i, j):
        super().__init__(master, i, j)
        self.face = Label(self.master.frame, text="♜", font=("consolas", 30),
                          bg="yellow" if dict(self.master.frames[self.x][self.y])["background"] == "yellow" else "brown",
                          fg=self.color,)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class BlackKnight(BlackPiece):
    def __init__(self, master, i, j):
        super().__init__(master, i, j)
        self.face = Label(self.master.frame, text="♞", font=("consolas", 30), fg=self.color,
                          bg="yellow" if dict(self.master.frames[self.x][self.y])["background"] == "yellow" else "brown",)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class BlackBishop(BlackPiece):
    def __init__(self, master, i, j):
        super().__init__(master, i, j)
        self.face = Label(self.master.frame, text="♝", font=("consolas", 30), fg=self.color,
                          bg="yellow" if dict(self.master.frames[self.x][self.y])["background"] == "yellow" else "brown",)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class BlackQueen(BlackPiece):
    def __init__(self, master, i, j):
        super().__init__(master, i, j)
        self.face = Label(self.master.frame, text="♛", font=("consolas", 30), fg=self.color,
                          bg="yellow" if dict(self.master.frames[self.x][self.y])["background"] == "yellow" else "brown",)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class BlackKing(BlackPiece):
    def __init__(self, master, i, j):
        super().__init__(master, i, j)
        self.face = Label(self.master.frame, text="♚", font=("consolas", 30), fg=self.color,
                          bg="yellow" if dict(self.master.frames[self.x][self.y])["background"] == "yellow" else "brown",)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")

class Board:
    def __init__(self, master):
        self.master = master
        self.frame = Frame(self.master, bd=5, relief=SUNKEN, bg= "brown")
        self.frames = [[],[],[],[],[],[],[],[]]
        for i in range(8):
            for j in range(8):
                colour = "yellow" if (i+j)%2==0 else "brown"
                box = Label(self.frame, bg= colour, height=2, width=5, font=("consolas", 20))
                box.grid(row=i, column=j)
                self.frames[i].append(box)
                box.update()
        self.frame.pack()

class Game:
    def __init__(self, master):
        self.master = master
        self.board = Board(self.master)
        self.init_board = [
            ["♜", "♞", "♝", "♛", "♚", "♝", "♞", "♜"],
            ["♟", "♟", "♟", "♟", "♟", "♟", "♟", "♟"],
            ["", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", ""],
            ["♙", "♙", "♙", "♙", "♙", "♙", "♙", "♙"],
            ["♖", "♘", "♗", "♕", "♔", "♗", "♘", "♖"]]

        self.piece_dict = {"♟": BlackPawn, "♜": BlackRook, "♞": BlackKnight, "♝": BlackBishop, "♛": BlackQueen, "♚": BlackKing,
                           "♙": WhitePawn, "♖": WhiteRook, "♘": WhiteKnight, "♗": WhiteBishop, "♕": WhiteQueen, "♔": WhiteKing}
        i = 0
        for line in self.init_board:
            j = 0
            for box in line:
                for key,value in self.piece_dict.items():
                    if box == key:
                        value(self.board, i,j)
                j+=1
            i+=1



