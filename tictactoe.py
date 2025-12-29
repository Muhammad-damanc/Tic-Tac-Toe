from tkinter import *
import random

def next_turn(row, column):

    global player

    if buttons [row][column]["text"] == "" and winner_checker() is False:
        buttons [row][column]["text"] = player

        if winner_checker() is False:
            player = players [ (players.index(player) + 1) % 2 ]
            label.config(text=player + " turn")
        elif winner_checker() is True:
            label.config(text=player + " wins!")
        elif empty_spots() is False:
            label.config(text="It's a tie!")
    else:
        buttons [row][column]["text"] = player

        if winner_checker() is False:
            player = players [ (players.index(player) + 1) % 2 ]
            label.config(text=player + " turn")
        elif winner_checker() is True:
            label.config(text=player + " wins!")
        elif empty_spots() is False:
            label.config(text="It's a tie!")



def winner_checker():
    
    for row in range (3):
        if buttons [row][0]["text"] == buttons [row][1]["text"] == buttons [row][2]["text"] != "":
            return True
    
    for column in range (3):
        if buttons [0][column]["text"] == buttons [1][column]["text"] == buttons [2][column]["text"] != "":
            return True     
   
    if buttons [0][0]["text"] == buttons [1][1]["text"] == buttons [2][2]["text"] != "":
        return True
    
    elif buttons [0][2]["text"] == buttons [1][1]["text"] == buttons [2][0]["text"] != "":
        return True
    
    elif empty_spots() is False:
        return "Tie"
    
    else:
        return False

def empty_spots():
    
    spaces = 9

    for row in range (3):
        for column in range (3):
            if buttons [row][column]["text"] != "":
                spaces -= 1

    if spaces == 0:
        return False
    else:
        return True

def new_game():
    
    global player
    player = random.choice(players)
    label.config(text=player + " turn")

    for row in range (3):
        for column in range (3):
            buttons [row][column].config(text="")


window = Tk()
window.title("Tic Tac Toe")
players = ["X", "O"]
player = random.choice(players)
buttons = [[0, 0, 0],
           [0, 0, 0],
           [0, 0, 0]]
label = Label(text=player + " turn", font=('consolas', 40))
label.pack(side="top")
reset_button = Button(text="Restart", font=('consolas', 20), command=new_game)
reset_button.pack(side="top")

frame = Frame(window)
frame.pack()

for row in range (3):
    for column in range (3):
        buttons[row][column] = Button(frame, text="", font=('consolas', 40), width=5, height=2,
                                      command=lambda r=row, c=column: next_turn(r, c))
        buttons[row][column].grid(row=row, column=column)

window.mainloop()
