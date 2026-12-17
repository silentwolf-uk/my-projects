from pieces import *



class Board:
    def __init__(self, master):
        self.master = master
        self.frame = Frame(self.master, bd=5, relief=SUNKEN, bg= "brown")
        self.frames = [[],[],[],[],[],[],[],[]]
        for i in range(8):
            for j in range(8):
                colour = "yellow" if (i+j)%2==0 else "brown"
                box = Label(self.frame, bg= colour, height=2, width=5, font=("consolas", 20),fg= "green")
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



