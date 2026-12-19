from tkinter import *

class Piece:
    pieces= []
    def __init__(self, board, i, j):
        self.x = i
        self.y = j
        self.board= board
        self.pieces.append(self)


class WhitePiece(Piece):
    def __init__(self, board, i, j):
        super().__init__(board, i, j)
        self.color = "white"
class BlackPiece(Piece):
    def __init__(self, board, i, j):
        super().__init__(board, i, j)
        self.color = "black"

class WhitePawn(WhitePiece):
    def __init__(self, board, i, j):
        super().__init__(board, i, j)
        self.face = Label(self.board.frame, text="♟", font=("consolas", 30), fg=self.color,
                          bg="yellow" if dict(self.board.frames[self.x][self.y])["background"] == "yellow" else "brown",)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class WhiteRook(WhitePiece):
    def __init__(self, board, i, j):
        super().__init__(board, i, j)
        self.face = Label(self.board.frame, text="♜", font=("consolas", 30),
                          bg="yellow" if dict(self.board.frames[self.x][self.y])["background"] == "yellow" else "brown",
                          fg=self.color,)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class WhiteKnight(WhitePiece):
    def __init__(self, board, i, j):
        super().__init__(board, i, j)
        self.face = Label(self.board.frame, text="♞", font=("consolas", 30),
                          bg="yellow" if dict(self.board.frames[self.x][self.y])["background"] == "yellow" else "brown",
                          fg=self.color,)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class WhiteBishop(WhitePiece):
    def __init__(self, board, i, j):
        super().__init__(board, i, j)
        self.face = Label(self.board.frame, text="♝", font=("consolas", 30),
                          bg="yellow" if dict(self.board.frames[self.x][self.y])["background"] == "yellow" else "brown",
                          fg=self.color, )
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class WhiteQueen(WhitePiece):
    def __init__(self, board, i, j):
        super().__init__(board, i, j)
        self.face = Label(self.board.frame, text="♛", font=("consolas", 30),
                          bg="yellow" if dict(self.board.frames[self.x][self.y])["background"] == "yellow" else "brown",
                          fg=self.color,)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class WhiteKing(WhitePiece):
    def __init__(self, board, i, j):
        super().__init__(board, i, j)
        self.face = Label(self.board.frame, text="♚", font=("consolas", 30),
                          bg="yellow" if dict(self.board.frames[self.x][self.y])["background"] == "yellow" else "brown",
                          fg=self.color,)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class BlackPawn(BlackPiece):
    def __init__(self, board, i, j):
        super().__init__(board, i, j)
        self.face = Label(self.board.frame, text="♟", font=("consolas", 30),
                          bg="yellow" if dict(self.board.frames[self.x][self.y])["background"] == "yellow" else "brown",
                          fg=self.color,)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
        self.legal_move = [(1,0) if self.x != 1 else (1,0),(2,0)]
    def move(self, event):
        for piece in self.pieces:
            piece.face.configure(bg= "yellow" if dict(piece.board.frames[piece.x][piece.y])["background"] == "yellow" else "brown")
            piece.face.unbind("<Button-1>")
        self.face.configure(bg= "blue")
        for line in self.board.frames:
            for box in line:
                box.configure(text= "")
                box.unbind("<Button-1>")
        for piece in self.pieces:
            if piece.color == self.color:
                piece.face.bind("<Button-1>", piece.move)
        axes = []
        for axis in self.legal_move:
            axes.append((axis[0] + self.x, axis[1] + self.y))
        for axe in axes:
            self.board.frames[axe[0]][axe[1]].config(text="•")
            self.board.frames[axe[0]][axe[1]].bind("<Button-1>", self.target_box)
    def target_box(self, event):
        tar = event.widget.grid_info()
        self.face.grid_configure(row= tar['row'],column= tar['column'])
        self.x, self.y = tar['row'], tar['column']
        for line in self.board.frames:
            for box in line:
                box.configure(text= "")
                box.unbind("<Button-1>")



class BlackRook(BlackPiece):
    def __init__(self, board, i, j):
        super().__init__(board, i, j)
        self.face = Label(self.board.frame, text="♜", font=("consolas", 30),
                          bg="yellow" if dict(self.board.frames[self.x][self.y])["background"] == "yellow" else "brown",
                          fg=self.color,)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class BlackKnight(BlackPiece):
    def __init__(self, board, i, j):
        super().__init__(board, i, j)
        self.face = Label(self.board.frame, text="♞", font=("consolas", 30), fg=self.color,
                          bg="yellow" if dict(self.board.frames[self.x][self.y])["background"] == "yellow" else "brown",)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class BlackBishop(BlackPiece):
    def __init__(self, board, i, j):
        super().__init__(board, i, j)
        self.face = Label(self.board.frame, text="♝", font=("consolas", 30), fg=self.color,
                          bg="yellow" if dict(self.board.frames[self.x][self.y])["background"] == "yellow" else "brown",)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class BlackQueen(BlackPiece):
    def __init__(self, board, i, j):
        super().__init__(board, i, j)
        self.face = Label(self.board.frame, text="♛", font=("consolas", 30), fg=self.color,
                          bg="yellow" if dict(self.board.frames[self.x][self.y])["background"] == "yellow" else "brown",)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")
class BlackKing(BlackPiece):
    def __init__(self, board, i, j):
        super().__init__(board, i, j)
        self.face = Label(self.board.frame, text="♚", font=("consolas", 30), fg=self.color,
                          bg="yellow" if dict(self.board.frames[self.x][self.y])["background"] == "yellow" else "brown",)
        self.face.grid(row=self.x, column=self.y, padx=5, pady=5)
        self.face.bind("<Button-1>", self.move)
    def move(self, event):
        self.face.configure(bg= "blue")


