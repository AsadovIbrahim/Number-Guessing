import random
import tkinter as tk
from tkinter import messagebox

def generate_random_number():
    return random.randint(1, 100)

num1 = generate_random_number()
attempts = 0

def check_guess():
    global attempts, num1
    
    user_guess = int(entry.get())
    attempts += 1

    if user_guess < num1:
        result_label.config(text="Higher! Try again.")
    elif user_guess > num1:
        result_label.config(text="Lower! Try again.")
    else:
        play_again = messagebox.askyesno(
            "Congratulations",
            f"You guessed the number {num1} in {attempts} attempts.\nDo you want to play again?"
        )
        if play_again:
            num1 = generate_random_number()
            attempts = 0
            result_label.config(text="New game started! Guess again.")
            entry.delete(0, tk.END)
        else:
            root.destroy()

root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("400x300")

title = tk.Label(root, text="Guess the number between 1 and 100")
title.pack(pady=30)

entry = tk.Entry(root)
entry.pack()

guess_button = tk.Button(root, text="Guess", command=check_guess)
guess_button.pack(pady=5)

result_label = tk.Label(root, text="")
result_label.pack(pady=10)

root.mainloop()