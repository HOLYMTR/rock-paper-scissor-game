import tkinter
import random


mainwindow = tkinter.Tk()
mainwindow.title("Rock Paper Scissors")
mainwindow.geometry("500x500")


choices = ["Rock", "Paper", "Scissors"]


result_label = tkinter.Label(mainwindow, text="Choose Rock, Paper, or Scissors", font=("Arial", 12))
result_label.pack(pady=20)


def play(user_choice):
    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        result = "Draw!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win!"
    else:
        result = "Computer Wins!"

    result_label.config(
        text=f"You chose: {user_choice}\nComputer chose: {computer_choice}\n\n{result}"
    )


rock_btn = tkinter.Button(mainwindow, text="Rock", width=10, command=lambda: play("Rock"))
rock_btn.pack(pady=5)

paper_btn = tkinter.Button(mainwindow, text="Paper", width=10, command=lambda: play("Paper"))
paper_btn.pack(pady=5)

scissors_btn = tkinter.Button(mainwindow, text="Scissors", width=10, command=lambda: play("Scissors"))
scissors_btn.pack(pady=5)


mainwindow.mainloop()
