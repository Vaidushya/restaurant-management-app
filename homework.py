from tkinter import *
import random

root = Tk()
root.geometry("400x400")
root.title("Rock Paper Scissors Game")

user_score = 0
comp_score = 0
final_score = 5
choices = ["Rock", "Paper", "Scissors"]

def play(user_choice):
    global user_score, comp_score
    comp_choice = random.choice(choices)
    result = ""
    if user_choice == comp_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and comp_choice == "Scissors") or \
         (user_choice == "Paper" and comp_choice == "Rock") or \
         (user_choice == "Scissors" and comp_choice == "Paper"):
        result = "You Win!"
        user_score += 1
    else:
        result = "You Lose!"
        comp_score += 1

    # Update the GUI with the result and scores
    result_label.config(text=result)
    user_score_label.config(text=f"User Score: {user_score}")
    comp_score_label.config(text=f"Computer Score: {comp_score}")

    # Check if game is over
    if user_score == final_score or comp_score == final_score:
        result_label.config(text="Game Over!")
        rock_button.config(state=DISABLED)
        paper_button.config(state=DISABLED)
        scissors_button.config(state=DISABLED)
        if user_score == final_score:
            final_result_label.config(text="Congratulations kid! You won this time!")
        else:
            final_result_label.config(text="Hah Looser! Computer won the game!")

# GUI Elements
title_label = Label(root, text="Rock Paper Scissors", font=("Arial", 20))
result_label = Label(root, text="", font=("Arial", 16))
user_score_label = Label(root, text="User Score: 0", font=("Arial", 14))
comp_score_label = Label(root, text="Computer Score: 0", font=("Arial", 14))
final_result_label = Label(root, text="", font=("Arial", 16))
rock_button = Button(root, text="Rock", command=lambda: play("Rock"), width=10)
paper_button = Button(root, text="Paper", command=lambda: play("Paper"), width=10)
scissors_button = Button(root, text="Scissors", command=lambda: play("Scissors"), width=10)

# Placing GUI Elements
title_label.pack(pady=10)
rock_button.pack(pady=5)
paper_button.pack(pady=5)
scissors_button.pack(pady=5)
result_label.pack(pady=10)
user_score_label.pack(pady=5)
comp_score_label.pack(pady=5)
final_result_label.pack(pady=10)

root.mainloop()