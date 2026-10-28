from tkinter import *
from random import choice

def winner(computer_choice, user_choice):
    if user_choice == "rock" and computer_choice == "paper":
        return "You lose!!!\n Paper covers rock"
    elif user_choice == "paper" and computer_choice == "scissors":
        return "You lose!!!\n scissors cuts paper"
    elif user_choice == "scissors" and computer_choice == "rock":
        return "You lose!!!\n rock smashes scissors"
    elif user_choice == "paper" and computer_choice == "rock":
        return "You WIN!!!\n paper covers rock"
    elif user_choice == "scissors" and computer_choice == "paper":
        return "You WIN!!!\nscissors cuts paper"
    elif user_choice == "rock" and computer_choice == "scissors":
        return "You WIN!!!\n rock smashes scissors"
    else: return "Wow, It's a TIE"
def update_game_label(text):
    global game_label
    game_label.destroy()
    game_label = Label(rps, text=f"{text}", anchor="n", font=("consolas", 30),
                       bd=10, fg="green", relief=SUNKEN, bg="red", height=3, width=35)
    game_label.place(x=0,y=0)
def update_score_board():
    global score_board
    score_board.destroy()
    global user_score, computer_score
    score_board = Label(rps,text=f"You: {user_score}    | Computer: {computer_score}",anchor="n",font=("consolas",30))
    score_board.place(x=150, y=170)
def engine(computer_choice, user_choice):
    global user_score, computer_score
    if user_choice == "rock" and computer_choice == "paper":
        computer_score = computer_score + 1
    elif user_choice == "paper" and computer_choice == "scissors":
        computer_score = computer_score + 1
    elif user_choice == "scissors" and computer_choice == "rock":
        computer_score = computer_score + 1
    elif user_choice == "paper" and computer_choice == "rock":
        user_score = user_score + 1
    elif user_choice == "scissors" and computer_choice == "paper":
        user_score = user_score + 1
    elif user_choice == "rock" and computer_choice == "scissors":
        user_score = user_score + 1
def highlight(computer_choice):
    for label in computer_choice_frame.winfo_children():
        if computer_choice == label["text"]:
            label.config(bg="green")
        else:
            label.config(bg="black")
def rock_move():
    computer_choice = choice(["rock", "paper", "scissors"])
    highlight(computer_choice)
    user_choice = "rock"
    engine(computer_choice,user_choice)
    update_score_board()
    won = winner(computer_choice,user_choice)
    update_game_label(won)
    check_score()
def paper_move():
    computer_choice = choice(["rock", "paper", "scissors"])
    highlight(computer_choice)
    user_choice = "paper"
    engine(computer_choice,user_choice)
    update_score_board()
    won = winner(computer_choice,user_choice)
    update_game_label(won)
    check_score()
def scissors_move():
    computer_choice = choice(["rock", "paper", "scissors"])
    highlight(computer_choice)
    user_choice = "scissors"
    engine(computer_choice,user_choice)
    update_score_board()
    won = winner(computer_choice,user_choice)
    update_game_label(won)
    check_score()
def end_game():
    display = Frame(rps, bg = "black", height = 650, width = 800)
    def who_won():
        if user_score > computer_score:
            return "green"
        elif user_score < computer_score:
            return "red"
        else:
            return "yellow"
    def winner_message():
        if user_score > computer_score:
            return "CONGRATULATIONS!, YOU WIN!!!"
        elif user_score < computer_score:
            return "OOPS!, YOU LOST"
        else:
            return "WOW!, IT IS A TIE"
    color = who_won()
    text = winner_message()
    end_frame = Frame(display, bg = color, height = 30, width = 80, bd = 10, relief=SUNKEN)
    end_statement = Label(end_frame, text = text, font = ("consolas",30,"bold"), bg=color)
    end_statement.grid(row=0,column=0,columnspan=2)
    end_score = Label(end_frame, width= 26,
                      text=f"You: {user_score}  | Computer: {computer_score}",bg=color,font=("consolas",30))
    end_score.grid(row=1,column=0,columnspan=2)
    play_again = Button(end_frame, text="Play Again", fg="black", bg=color,command = game_init)
    quitter = Button(end_frame, text="Quit", fg="black", bg=color,command=die)
    play_again.grid(row=2,column=0)
    quitter.grid(row=2,column=1)
    end_frame.place(x=120,y=250)
    display.place(x=0,y=0)
def die():
    quit()
def game_init():
    global user_score,computer_score,score_board,computer_choice_frame,computer,rock_label,paper_label,\
            scissors_label,game_label,choices,instruments,end
    global winner,update_game_label,update_score_board,engine,highlight,\
            rock_move,paper_move,scissors_move,end_game,die
    rps_ag = Frame(rps,bg="black",height=650,width=800)
    game_label = Label(rps,text=f"Pick your instrument\ngame ends at 10",anchor="n"
                                  ,font=("consolas",30), bd= 10,fg= "green", relief=SUNKEN
                                  ,bg="red",height=3,width=35)
    game_label.place(x=0,y=0)

    user_score = 0
    computer_score = 0
    score_board = Label(rps,text=f"You: {user_score}   | Computer: {computer_score}",anchor="n",font=("consolas",30))
    score_board.place(x=150,y=170)

    computer_choice_frame = Frame(rps,bg="black",bd=10, relief=SUNKEN)
    computer = Label(computer_choice_frame, bg ="black",fg="white",text="Computer Choice",font=("consolas",20),bd= 10,relief=SUNKEN)
    computer.grid(row=0,column=0,columnspan=3)
    rock_label= Label(computer_choice_frame,bg ="black",fg="white",text="rock",font=("consolas",20))
    rock_label.grid(row=1,column=0)
    paper_label= Label(computer_choice_frame,bg ="black",fg="white",text="paper",font=("consolas",20))
    paper_label.grid(row=1,column=1)
    scissors_label= Label(computer_choice_frame,bg="black",fg="white",text="scissors",font=("consolas",20))
    scissors_label.grid(row=1,column=2)
    computer_choice_frame.place(x=250,y=230)

    choices = Frame(rps,bg ="black",bd=10,relief=SUNKEN)
    instruments = Label(choices, text="Instruments", fg="yellow", bg="black",font=("consolas",20))
    instruments.grid(row=0,column=0,columnspan=3)
    rock = Button(choices, text="Rock", fg="brown", bg="black", font=("consolas",20)
                  ,command= rock_move)
    rock.grid(row=1,column=0)
    paper = Button(choices, text="Paper", fg="white", bg="black", font=("consolas",20),
                   command= paper_move)
    paper.grid(row=1,column=1)
    scissors = Button(choices, text="Scissors", fg="#433333", bg="black", font=("consolas",20),
                      command= scissors_move)
    scissors.grid(row=1,column=2)
    choices.place(x=220,y=350)

    end = Button(rps, text="End game", fg="brown", bg="red",command=end_game,font=("consolas",20))
    end.place(x=300,y=600)
    ending = Button(rps, text="X", fg="brown", bg="red",command=end_game,font=("consolas",10))
    ending.place(x=785,y=0)
    rps_ag.place(x=0,y=0)
def check_score():
    global user_score,computer_score
    if user_score > 9 or computer_score > 9:
        end_game()

rps = Tk()
rps.title("Rock Paper Scissors")
rps.geometry("800x650")
rps.resizable(False,False)
rps.configure(background="black")

game_label = Label(rps,text=f"Pick your instrument\ngame ends at 10",anchor="n"
                              ,font=("consolas",30), bd= 10,fg= "green", relief=SUNKEN
                              ,bg="red",height=3,width=35)
game_label.place(x=0,y=0)

user_score = 0
computer_score = 0
score_board = Label(rps,text=f"You: {user_score}   | Computer: {computer_score}",anchor="n",font=("consolas",30))
score_board.place(x=150,y=170)

computer_choice_frame = Frame(rps,bg="black",bd=10, relief=SUNKEN)
computer = Label(computer_choice_frame, bg ="black",fg="white",text="Computer Choice",font=("consolas",20),bd= 10,relief=SUNKEN)
computer.grid(row=0,column=0,columnspan=3)
rock_label= Label(computer_choice_frame,bg ="black",fg="white",text="rock",font=("consolas",20))
rock_label.grid(row=1,column=0)
paper_label= Label(computer_choice_frame,bg ="black",fg="white",text="paper",font=("consolas",20))
paper_label.grid(row=1,column=1)
scissors_label= Label(computer_choice_frame,bg="black",fg="white",text="scissors",font=("consolas",20))
scissors_label.grid(row=1,column=2)
computer_choice_frame.place(x=250,y=230)

choices = Frame(rps,bg ="black",bd=10,relief=SUNKEN)
instruments = Label(choices, text="Instruments", fg="yellow", bg="black",font=("consolas",20))
instruments.grid(row=0,column=0,columnspan=3)
rock = Button(choices, text="Rock", fg="brown", bg="black", font=("consolas",20)
              ,command= rock_move)
rock.grid(row=1,column=0)
paper = Button(choices, text="Paper", fg="white", bg="black", font=("consolas",20),
               command= paper_move)
paper.grid(row=1,column=1)
scissors = Button(choices, text="Scissors", fg="#433333", bg="black", font=("consolas",20),
                  command= scissors_move)
scissors.grid(row=1,column=2)
choices.place(x=220,y=350)

end = Button(rps, text="End game", fg="brown", bg="red",command=end_game,font=("consolas",20))
end.place(x=300,y=600)
end = Button(rps, text="X", fg="brown", bg="red",command=end_game,font=("consolas",10))
end.place(x=785,y=0)

rps.mainloop()