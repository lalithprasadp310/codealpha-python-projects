import random
import tkinter as tk
from tkinter import messagebox

words = ["apple", "tiger", "robot", "chair"]

score = 0

def start_game():
    global word, guessed, attempts
    word = random.choice(words)
    guessed = set()
    attempts = 6

    word_label.config(text="_ " * len(word))
    attempts_label.config(text=f"Attempts: {attempts}")
    status.config(text="")
    entry.config(state="normal")
    guess_btn.config(state="normal")

def guess():
    global attempts, score

    letter = entry.get().lower()
    entry.delete(0, tk.END)

    if not letter:
        return

    if letter in guessed:
        status.config(text="Already guessed!")
        return

    guessed.add(letter)
    status.config(text="")

    if letter not in word:
        attempts -= 1

    display = " ".join([l if l in guessed else "_" for l in word])
    word_label.config(text=display)
    attempts_label.config(text=f"Attempts: {attempts}")

    if "_" not in display:
        score += 1
        score_label.config(text=f"Score: {score}")
        messagebox.showinfo("Result", "🎉 You Won!")
        end_game()

    elif attempts == 0:
        messagebox.showerror("Result", f"💀 You Lost! Word: {word}")
        end_game()

def end_game():
    entry.config(state="disabled")
    guess_btn.config(state="disabled")

def restart():
    start_game()

# GUI setup
root = tk.Tk()
root.title("Hangman Pro")

word_label = tk.Label(root, font=("Arial", 20))
word_label.pack()

attempts_label = tk.Label(root)
attempts_label.pack()

score_label = tk.Label(root, text="Score: 0", font=("Arial", 12))
score_label.pack()

entry = tk.Entry(root)
entry.pack()

guess_btn = tk.Button(root, text="Guess", command=guess)
guess_btn.pack()

status = tk.Label(root, text="", fg="red")
status.pack()

restart_btn = tk.Button(root, text="Restart", command=restart)
restart_btn.pack(pady=10)

start_game()
root.mainloop()