import tkinter as tk
from tkinter import messagebox
import random
import time

# -------------------- WORD CATEGORIES --------------------
categories = {
    "Countries": ['India', 'France', 'Germany', 'Canada', 'Australia'],
    # "Planets": ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter'],
    "Planets": ['Mars'],
    "Fruits": ['Apple', 'Banana', 'Orange', 'Grapes', 'Mango']
}

# -------------------- MAIN APP --------------------
window = tk.Tk()
window.title("Hangman Game")
window.geometry("800x600")
window.config(bg="lightblue")

# -------------------- GLOBAL VARIABLES --------------------
chosen_word = ""
display = []
lives = 6
start_time = 0
time_limit = 60
game_running = False

# -------------------- FRAMES --------------------
welcome_frame = tk.Frame(window, bg="lightblue")
game_frame = tk.Frame(window, bg="lightblue")

# -------------------- GAME SCREEN ELEMENTS (long-lived) --------------------
word_label = tk.Label(game_frame, text="", font=("Courier", 30, "bold"), bg="lightblue")
wrong_label = tk.Label(game_frame, text="Wrong guesses: ", font=("Comic Sans MS", 14), bg="lightblue")
timer_label = tk.Label(game_frame, text="Time: 30s", font=("Comic Sans MS", 14), bg="lightblue")
entry = tk.Entry(game_frame, font=("Comic Sans MS", 18), width=5, justify="center")
canvas = tk.Canvas(game_frame, width=150, height=200, bg="lightblue", highlightthickness=0)
message_label = tk.Label(game_frame, text="", font=("Comic Sans MS", 16, "bold"), bg="lightblue", fg="green")

# -------------------- UTILITIES --------------------
def clear_frame():
    """
    Pack-forget the top-level frames so nothing shows,
    destroy welcome_frame's children so they don't accumulate,
    but only pack_forget game_frame's children (we keep those widget objects alive).
    """
    # hide whatever frames are currently packed
    for widget in window.winfo_children():
        widget.pack_forget()

    # destroy welcome widgets (we recreate them each time)
    for w in welcome_frame.winfo_children():
        w.destroy()

    # for game widgets (which are global objects), just remove them from view
    for w in game_frame.winfo_children():
        w.pack_forget()

# -------------------- WELCOME SCREEN --------------------
def show_welcome():
    clear_frame()
    welcome_frame.pack(expand=True, fill="both")

    title = tk.Label(welcome_frame, text="Welcome to Hangman!", font=("Comic Sans MS", 22, "bold"), bg="lightblue")
    title.pack(pady=20)

    subtitle = tk.Label(welcome_frame, text="Choose a Category", font=("Comic Sans MS", 16), bg="lightblue")
    subtitle.pack(pady=10)

    for cat in categories.keys():
        btn = tk.Button(welcome_frame, text=cat, font=("Comic Sans MS", 14), command=lambda c=cat: start_game(c))
        btn.pack(pady=8)

# -------------------- DRAWING HANGMAN --------------------
def draw_hangman(stage):
    canvas.delete("all")
    # Gallows
    canvas.create_line(20, 180, 120, 180, width=3)
    canvas.create_line(70, 20, 70, 180, width=3)
    canvas.create_line(70, 20, 120, 20, width=3)
    canvas.create_line(120, 20, 120, 40, width=3)

    if stage <= 5:
        canvas.create_oval(105, 40, 135, 70, width=3)     # Head
    if stage <= 4:
        canvas.create_line(120, 70, 120, 120, width=3)    # Body
    if stage <= 3:
        canvas.create_line(120, 80, 100, 100, width=3)    # Left arm
    if stage <= 2:
        canvas.create_line(120, 80, 140, 100, width=3)    # Right arm
    if stage <= 1:
        canvas.create_line(120, 120, 100, 150, width=3)   # Left leg
    if stage == 0:
        canvas.create_line(120, 120, 140, 150, width=3)   # Right leg

# -------------------- GAME LOGIC --------------------
def start_game(category):
    global chosen_word, display, lives, start_time, game_running
    chosen_word = random.choice(categories[category]).lower()
    display = ['_'] * len(chosen_word)
    lives = 6
    game_running = True
    start_time = time.time()

    clear_frame()
    game_frame.pack(expand=True, fill="both")

    # create a transient category label (ok to recreate each time)
    tk.Label(game_frame, text=f"Category: {category}", font=("Comic Sans MS", 16, "bold"), bg="lightblue").pack(pady=5)
    timer_label.pack()
    canvas.pack(pady=10)
    draw_hangman(lives)

    # long-lived widgets: configure and pack
    word_label.config(text=" ".join(display))
    word_label.pack(pady=20)

    wrong_label.config(text="Wrong guesses: ")
    wrong_label.pack()

    entry.pack(pady=10)
    entry.focus()

    guess_button = tk.Button(game_frame, text="Guess", font=("Comic Sans MS", 14), command=make_guess)
    guess_button.pack()

    message_label.config(text="", fg="green")
    message_label.pack(pady=10)

    update_timer()

def make_guess():
    global lives, game_running
    if not game_running:
        return

    guess = entry.get().lower()
    entry.delete(0, tk.END)

    if len(guess) != 1 or not guess.isalpha():
        messagebox.showinfo("Invalid", "Please enter a single letter!")
        return

    if guess in chosen_word:
        for i in range(len(chosen_word)):
            if chosen_word[i] == guess:
                display[i] = guess
        word_label.config(text=" ".join(display))
        if "_" not in display:
            game_running = False
            show_result(True)
    else:
        lives -= 1
        wrong_label.config(text=wrong_label.cget("text") + " " + guess)
        draw_hangman(lives)
        if lives == 0:
            game_running = False
            show_result(False)

def show_result(won):
    # remove input and guess button (but keep the long-lived widgets so we can reuse them)
    # We specifically hide Buttons and Entry widgets inside game_frame
    for widget in list(game_frame.winfo_children()):
        if isinstance(widget, tk.Button) or isinstance(widget, tk.Entry):
            widget.pack_forget()

    if won:
        message_label.config(text=f"🎉 You guessed it! The word was '{chosen_word.title()}'", fg="green")
    else:
        message_label.config(text=f"💀 You lost! The word was '{chosen_word.title()}'", fg="red")

    play_again_btn = tk.Button(game_frame, text="Play Again", font=("Comic Sans MS", 14), command=show_welcome)
    play_again_btn.pack(pady=10)

    quit_btn = tk.Button(text="Quit", font=("Comic Sans MS", 14), command=window.destroy)
    quit_btn.pack(pady=4)


def update_timer():
    global game_running
    if not game_running:
        return

    elapsed = int(time.time() - start_time)
    remaining = time_limit - elapsed
    if remaining <= 0:
        timer_label.config(text="Time: 0s")
        game_running = False
        show_result(False)
        return
    else:
        timer_label.config(text=f"Time: {remaining}s")
        window.after(1000, update_timer)

# -------------------- START APP --------------------
show_welcome()
window.mainloop()
