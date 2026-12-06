
import tkinter as tk
import random

# ================= COLORS =================

BG = "#0B1120"
PANEL = "#151F32"
CARD = "#1C2940"
WHITE = "#F8FAFC"
MUTED = "#94A3B8"
BLUE = "#38BDF8"
GREEN = "#22C55E"
YELLOW = "#FBBF24"
RED = "#F87171"
KEY_BG = "#293850"

# ================= WORD DATABASE =================

WORDS = {
    "EASY": [
        "APPLE", "BALL", "CAT", "DOG", "SUN",
        "MOON", "BOOK", "TREE", "FISH", "MILK",
        "CAKE", "CHAIR", "TABLE", "HOUSE", "WATER",
        "BREAD", "SCHOOL", "HAPPY", "GREEN", "FLOWER",
        "GARDEN", "RIVER", "CLOCK", "PHONE", "SHOES",
        "DOOR", "WINDOW", "PENCIL", "ORANGE", "MANGO"
    ],

    "MEDIUM": [
        "BICYCLE", "MARKET", "KITCHEN", "TEACHER", "MORNING",
        "PICTURE", "BOTTLE", "BASKET", "RABBIT", "MONKEY",
        "DOCTOR", "VILLAGE", "STATION", "HOLIDAY", "AIRPORT",
        "COUNTRY", "FOOTBALL", "LAPTOP", "BLANKET", "CAMERA",
        "POCKET", "NUMBER", "HOSPITAL", "RAINBOW", "FARMER",
        "PILLOW", "TEMPLE", "TRAFFIC", "BEDROOM", "PARENTS"
    ],

    "HARD": [
        "ADVENTURE", "BEAUTIFUL", "CHOCOLATE", "UMBRELLA",
        "MOUNTAIN", "CALENDAR", "SANDWICH", "BIRTHDAY",
        "AIRPLANE", "SUNSHINE", "LIBRARY", "DINOSAUR",
        "WATERFALL", "STRAWBERRY", "BUTTERFLY", "PINEAPPLE",
        "TELEPHONE", "MEDICINE", "EXERCISE", "VACATION",
        "RESTAURANT", "CHAMPION", "WONDERFUL", "DANGEROUS",
        "REMEMBER", "IMPORTANT", "SURPRISE", "DELICIOUS",
        "ELEPHANT", "KEYBOARD"
    ]
}

LEVEL_COLORS = {
    "EASY": GREEN,
    "MEDIUM": YELLOW,
    "HARD": RED
}

# ================= GAME VARIABLES =================

selected_level = ""
secret_word = ""
guessed_letters = []
wrong_guesses = 0
max_attempts = 6
round_number = 0
game_over = False

# ================= MAIN WINDOW =================

root = tk.Tk()
root.title("Hangman Game | CodeAlpha")
root.geometry("1000x740")
root.minsize(850, 700)
root.configure(bg=BG)
root.resizable(True, True)

# ================= HELPER FUNCTIONS =================

def make_label(parent, text, size=12, color=WHITE,
               weight="normal", bg=None):

    return tk.Label(
        parent,
        text=text,
        font=("Segoe UI", size, weight),
        fg=color,
        bg=bg if bg else parent["bg"]
    )


def make_button(parent, text, command, bg,
                fg=WHITE, size=11, padx=18, pady=9):

    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Segoe UI", size, "bold"),
        bg=bg,
        fg=fg,
        activebackground=bg,
        activeforeground=fg,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=padx,
        pady=pady
    )


# ================= HEADER =================

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=30, pady=(12, 5))

make_label(
    header, "HANGMAN", 23, BLUE, "bold"
).pack(side="left")

make_label(
    header, "PYTHON WORD CHALLENGE", 10, MUTED, "bold"
).pack(side="right", pady=8)


# ================= HOME SCREEN =================

home_frame = tk.Frame(root, bg=BG)
home_frame.pack(fill="both", expand=True, padx=25)

make_label(
    home_frame,
    "Welcome to Hangman!",
    27,
    WHITE,
    "bold"
).pack(pady=(35, 5))

make_label(
    home_frame,
    "Choose your difficulty and start guessing.",
    12,
    MUTED
).pack(pady=(0, 25))

make_label(
    home_frame,
    "SELECT DIFFICULTY",
    11,
    BLUE,
    "bold"
).pack(pady=(0, 15))

level_cards = tk.Frame(home_frame, bg=BG)
level_cards.pack()

# ================= GAME SCREEN =================

game_frame = tk.Frame(root, bg=BG)

# ================= GAME VARIABLES UI =================

game_top = tk.Frame(game_frame, bg=BG)
game_top.pack(fill="x", pady=(5, 8))

level_badge = tk.Label(
    game_top,
    text="EASY",
    font=("Segoe UI", 11, "bold"),
    bg=GREEN,
    fg="#101827",
    padx=18,
    pady=6
)
level_badge.pack(side="left")

round_label = make_label(
    game_top, "ROUND 1", 12, WHITE, "bold"
)
round_label.pack(side="right", pady=6)

# ================= MAIN GAME CARD =================

game_card = tk.Frame(
    game_frame,
    bg=PANEL,
    highlightbackground="#293850",
    highlightthickness=1
)
game_card.pack(fill="both", expand=True)

# ================= HANGMAN DRAWING =================

canvas = tk.Canvas(
    game_card,
    width=280,
    height=165,
    bg=PANEL,
    highlightthickness=0
)
canvas.pack(pady=(5, 0))

def draw_hangman():

    canvas.delete("all")

    canvas.create_line(
        35, 150, 245, 150,
        fill="#64748B", width=4
    )

    canvas.create_line(
        80, 150, 80, 12,
        fill="#64748B", width=4
    )

    canvas.create_line(
        80, 12, 190, 12,
        fill="#64748B", width=4
    )

    canvas.create_line(
        190, 12, 190, 38,
        fill="#64748B", width=4
    )

    if wrong_guesses >= 1:
        canvas.create_oval(
            165, 38, 215, 88,
            outline=RED, width=3
        )

    if wrong_guesses >= 2:
        canvas.create_line(
            190, 88, 190, 125,
            fill=RED, width=3
        )

    if wrong_guesses >= 3:
        canvas.create_line(
            190, 98, 160, 120,
            fill=RED, width=3
        )

    if wrong_guesses >= 4:
        canvas.create_line(
            190, 98, 220, 120,
            fill=RED, width=3
        )

    if wrong_guesses >= 5:
        canvas.create_line(
            190, 125, 165, 145,
            fill=RED, width=3
        )

    if wrong_guesses >= 6:
        canvas.create_line(
            190, 125, 215, 145,
            fill=RED, width=3
        )


# ================= WORD DISPLAY =================

word_label = make_label(
    game_card, "", 25, BLUE, "bold"
)
word_label.pack(pady=(2, 5))

message_label = make_label(
    game_card,
    "Choose a letter to guess the word",
    11,
    MUTED
)
message_label.pack(pady=3)


# ================= ATTEMPTS =================

attempt_frame = tk.Frame(game_card, bg=PANEL)
attempt_frame.pack(pady=5)

make_label(
    attempt_frame,
    "REMAINING CHANCES",
    9,
    MUTED,
    "bold"
).pack()

attempt_label = make_label(
    attempt_frame,
    "6 / 6",
    15,
    GREEN,
    "bold"
)
attempt_label.pack(pady=2)

dots_frame = tk.Frame(game_card, bg=PANEL)
dots_frame.pack(pady=2)

attempt_dots = []

for i in range(max_attempts):

    dot = tk.Label(
        dots_frame,
        text="●",
        font=("Arial", 14),
        fg=GREEN,
        bg=PANEL
    )

    dot.pack(side="left", padx=5)
    attempt_dots.append(dot)


def update_attempts():

    remaining = max_attempts - wrong_guesses

    attempt_label.config(
        text=f"{remaining} / {max_attempts}",
        fg=GREEN if remaining > 2 else RED
    )

    for i, dot in enumerate(attempt_dots):

        dot.config(
            fg=GREEN if i < remaining else "#334155"
        )


# ================= KEYBOARD =================

make_label(
    game_card,
    "CHOOSE A LETTER",
    10,
    MUTED,
    "bold"
).pack(pady=(7, 3))

keyboard_frame = tk.Frame(game_card, bg=PANEL)
keyboard_frame.pack(pady=3)

letter_buttons = {}

def disable_all_buttons():

    for button in letter_buttons.values():
        button.config(state="disabled")


def enable_all_buttons():

    for button in letter_buttons.values():

        button.config(
            state="normal",
            bg=KEY_BG,
            fg=WHITE
        )


# ================= WORD LOGIC =================

def update_word():

    display = "   ".join(
        letter if letter in guessed_letters else "_"
        for letter in secret_word
    )

    word_label.config(text=display)


def check_win():

    return all(
        letter in guessed_letters
        for letter in secret_word
    )


# ================= BOTTOM BUTTON AREA =================

bottom_frame = tk.Frame(
    game_card,
    bg=PANEL
)
bottom_frame.pack(
    fill="x",
    padx=25,
    pady=(10, 15)
)

change_level_button = make_button(
    bottom_frame,
    "↩ CHANGE LEVEL",
    lambda: None,
    "#293850",
    WHITE,
    size=10,
    padx=18,
    pady=9
)
change_level_button.pack(side="left")

action_button = make_button(
    bottom_frame,
    "",
    lambda: None,
    GREEN,
    "#101827",
    size=10,
    padx=25,
    pady=9
)

# ================= CHANGE LEVEL =================

def change_level():

    game_frame.pack_forget()
    home_frame.pack(fill="both", expand=True, padx=25)


change_level_button.config(
    command=change_level
)


# ================= WIN =================

def win_game():

    global game_over

    game_over = True
    disable_all_buttons()

    message_label.config(
        text="🎉 PASS! YOU GUESSED THE WORD!",
        fg=GREEN
    )

    action_button.config(
        text="NEXT WORD  →",
        bg=GREEN,
        command=start_next_round
    )

    action_button.pack(side="right")


# ================= FAIL =================

def lose_game():

    global game_over

    game_over = True
    disable_all_buttons()

    word_label.config(
        text="  ".join(secret_word)
    )

    message_label.config(
        text="❌ GAME OVER! BETTER LUCK NEXT TIME",
        fg=RED
    )

    action_button.config(
        text="⟳ AGAIN / RESET",
        bg=BLUE,
        command=start_next_round
    )

    action_button.pack(side="right")


# ================= GUESS LETTER =================

def guess_letter(letter):

    global wrong_guesses

    if game_over:
        return

    button = letter_buttons[letter]

    button.config(
        state="disabled",
        bg="#475569",
        fg="#CBD5E1"
    )

    if letter in secret_word:

        guessed_letters.append(letter)

        message_label.config(
            text=f"✓ CORRECT GUESS: {letter}",
            fg=GREEN
        )

        update_word()

        if check_win():
            win_game()

    else:

        wrong_guesses += 1

        message_label.config(
            text=f"✗ WRONG GUESS: {letter}",
            fg=RED
        )

        draw_hangman()
        update_attempts()

        if wrong_guesses >= max_attempts:
            lose_game()


# ================= CREATE KEYBOARD =================

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

for index, letter in enumerate(alphabet):

    button = tk.Button(
        keyboard_frame,
        text=letter,
        font=("Segoe UI", 10, "bold"),
        width=4,
        height=1,
        bg=KEY_BG,
        fg=WHITE,
        activebackground=BLUE,
        activeforeground="#101827",
        relief="flat",
        bd=0,
        cursor="hand2",
        command=lambda l=letter: guess_letter(l)
    )

    button.grid(
        row=index // 9,
        column=index % 9,
        padx=5,
        pady=4,
        ipadx=2,
        ipady=3
    )

    letter_buttons[letter] = button


# ================= NEXT ROUND =================

def start_next_round():

    global secret_word
    global guessed_letters
    global wrong_guesses
    global game_over
    global round_number

    secret_word = random.choice(
        WORDS[selected_level]
    )

    guessed_letters = []
    wrong_guesses = 0
    game_over = False
    round_number += 1

    level_badge.config(
        text=selected_level,
        bg=LEVEL_COLORS[selected_level]
    )

    round_label.config(
        text=f"ROUND {round_number}"
    )

    message_label.config(
        text="Choose a letter to guess the word",
        fg=MUTED
    )

    action_button.pack_forget()

    enable_all_buttons()
    update_word()
    update_attempts()
    draw_hangman()


# ================= SELECT DIFFICULTY =================

def choose_level(level):

    global selected_level, round_number

    selected_level = level
    round_number = 0

    home_frame.pack_forget()

    game_frame.pack(
        fill="both",
        expand=True,
        padx=30
    )

    start_next_round()


# ================= LEVEL CARDS =================

level_info = [
    ("EASY", "Beginner Friendly", "Simple everyday words", GREEN),
    ("MEDIUM", "A Little Challenge", "Common longer words", YELLOW),
    ("HARD", "Expert Challenge", "Longer tricky words", RED)
]

for index, (level, heading, description, color) in enumerate(level_info):

    card = tk.Frame(
        level_cards,
        bg=CARD,
        width=245,
        height=205,
        highlightbackground="#334155",
        highlightthickness=1
    )

    card.grid(
        row=0,
        column=index,
        padx=9,
        pady=5
    )

    card.pack_propagate(False)

    make_label(
        card, level, 20, color, "bold"
    ).pack(pady=(20, 6))

    make_label(
        card, heading, 12, WHITE, "bold"
    ).pack(pady=4)

    make_label(
        card, description, 10, MUTED
    ).pack(pady=4)

    make_label(
        card, "30 WORDS", 10, color, "bold"
    ).pack(pady=5)

    make_button(
        card,
        "PLAY NOW  →",
        lambda l=level: choose_level(l),
        color,
        "#101827",
        size=10,
        padx=28,
        pady=8
    ).pack(pady=8)


make_label(
    home_frame,
    "90 WORDS  •  3 LEVELS  •  6 CHANCES",
    11,
    MUTED,
    "bold"
).pack(pady=25)


# ================= FOOTER =================

footer = make_label(
    root,
    "CODEALPHA PYTHON PROGRAMMING INTERNSHIP  •  MADE WITH PYTHON",
    8,
    MUTED
)

footer.pack(pady=7)

# ================= RUN =================

root.mainloop()
