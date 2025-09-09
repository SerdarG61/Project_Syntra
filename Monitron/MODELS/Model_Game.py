import tkinter as tk
import random
from PIL import Image, ImageTk

WIDTH = 600
HEIGHT = 800
START_LIVES = 3
BG_COLORS = ["#007bff"]
TOKENS = [
    {"emoji": "🪙", "label": "BTC", "points": 1},
    {"emoji": "🦊", "label": "ETH", "points": 2},
    {"emoji": "🐶", "label": "DOGE", "points": 3},
    {"emoji": "💎", "label": "GEM", "points": 5},
    {"emoji": "💀", "label": "FUD", "points": -1}
]
ELON_QUOTES = [
    "I love Bitcoin! 🚀", "FUD is just noise. 🔇", "To the moon! 🌕",
    "Power to the people. 💪", "Gem drop secured! 💎", "Not your keys, not your coins! 🔐"
]

class DeluxeCryptoCatcher:
    def __init__(self, root, happy, sad):
        self.root = root
        self.root.title("🪙 Elon's Crypto Catcher – Deluxe Edition")
        self.root.geometry(f"{WIDTH}x{HEIGHT}")
        self.root.resizable(False, False)

        self.happy = happy
        self.sad = sad
        self.level = 0
        self.score = 0
        self.lives = START_LIVES
        self.tokens = []
        self.bg_index = 0
        self.bg_color = BG_COLORS[0]
        self.running = True

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg=self.bg_color, highlightthickness=0)
        self.canvas.pack()

        self.status = tk.Label(root, text="", font=("Consolas", 14), bg=self.bg_color, fg="white")
        self.status.place(x=10, y=10)

        self.msg = tk.Label(root, text="", font=("Consolas", 14, "bold"), bg=self.bg_color, fg="yellow")
        self.msg.place(x=WIDTH // 2, y=10, anchor="n")

        self.load_player()
        self.bind_keys()
        self.update_ui()
        self.drop_token()
        self.update_game()
        self.animate_background()

    def load_player(self):
        try:
            happy_img = Image.open(self.happy).resize((64, 64), Image.Resampling.LANCZOS)
            sad_img = Image.open(self.sad).resize((64, 64), Image.Resampling.LANCZOS)
            self.happy_photo = ImageTk.PhotoImage(happy_img)
            self.sad_photo = ImageTk.PhotoImage(sad_img)
            self.player = self.canvas.create_image(WIDTH // 2, HEIGHT - 80, image=self.happy_photo)
        except:
            self.happy_photo = None
            self.sad_photo = None
            self.player = self.canvas.create_text(WIDTH // 2, HEIGHT - 70, text="🧑‍🚀", font=("Segoe UI Emoji", 30), fill="white")

    def set_player_expression(self, happy=True):
        if self.happy_photo and self.sad_photo:
            self.canvas.itemconfig(self.player, image=self.happy_photo if happy else self.sad_photo)

    def bind_keys(self):
        self.root.bind("<Left>", self.move_left)
        self.root.bind("<Right>", self.move_right)
        self.root.bind("<Return>", lambda e: self.restart_game() if not self.running else None)

    def move_left(self, e):
        if self.running:
            x, _ = self.canvas.coords(self.player)
            if x > 30:
                self.canvas.move(self.player, -40, 0)

    def move_right(self, e):
        if self.running:
            x, _ = self.canvas.coords(self.player)
            if x < WIDTH - 30:
                self.canvas.move(self.player, 40, 0)

    def drop_token(self):
        if not self.running:
            return

        x = random.randint(30, WIDTH - 30)

        # Dynamic FUD weighting based on level
        fud_weight = min(5, self.level)  # More FUDs as level increases
        weights = [1, 1, 1, 1, fud_weight]  # Matches order in TOKENS list

        token = random.choices(TOKENS, weights=weights, k=1)[0]
        color = "red" if token["points"] < 0 else "white"
        token_id = self.canvas.create_text(x, 0, text=f"{token['emoji']} {token['label']}", font=("Segoe UI Emoji",28),
                                           fill=color)
        self.tokens.append((token_id, token))

        delay = max(400, 1000 - self.score * 10)
        self.root.after(delay, self.drop_token)

    def update_game(self):
        if not self.running:
            return

        px, py = self.canvas.coords(self.player)
        for token_id, token_data in self.tokens[:]:
            self.canvas.move(token_id, 0, 6 + self.level)
            tx, ty = self.canvas.coords(token_id)
            if abs(px - tx) < 40 and abs(py - ty) < 40:
                self.handle_token(token_id, token_data)
            elif ty > HEIGHT:
                self.canvas.delete(token_id)
                self.tokens.remove((token_id, token_data))

        self.root.after(50, self.update_game)

    def handle_token(self, token_id, token_data):
        self.canvas.delete(token_id)
        self.tokens.remove((token_id, token_data))

        if token_data["points"] > 0:
            self.score += token_data["points"]
            self.random_quote()
            self.set_player_expression(happy=True)
        else:
            self.lives -= 1
            self.set_player_expression(happy=False)
            self.msg.config(text="FUD Hit! 💀", fg="red")

        self.update_ui()

        if self.lives <= 0:
            self.end_game()

    def update_ui(self):
        self.status.config(text=f"Score: {self.score}   ❤️ {self.lives}   🧠 Level: {self.level}")
        if self.score // 5 + 1 > self.level:
            self.level += 1
            self.msg.config(text=f"LEVEL UP! 🔥 Level {self.level}", fg="white")

    def random_quote(self):
        quote = random.choice(ELON_QUOTES)
        self.msg.config(text=quote, fg="white")
        self.root.after(2000, lambda: self.msg.config(text=""))

    def end_game(self):
        self.running = False
        self.canvas.create_text(WIDTH // 2, HEIGHT // 2, text="GAME OVER 💥", font=("Consolas", 26, "bold"), fill="white")
        self.msg.config(text="Druk op Enter om opnieuw te starten", fg="white")

    def restart_game(self):
        self.canvas.delete("all")
        self.tokens.clear()
        self.score = 0
        self.lives = START_LIVES
        self.level = 1
        self.running = True
        self.load_player()
        self.update_ui()
        self.drop_token()
        self.update_game()

    def animate_background(self):
        self.bg_index = (self.bg_index + 1) % len(BG_COLORS)
        self.bg_color = BG_COLORS[self.bg_index]
        self.canvas.config(bg=self.bg_color)
        self.status.config(bg=self.bg_color)
        self.msg.config(bg=self.bg_color)
        self.root.after(3000, self.animate_background)


def start_game(happy, sad):
    root = tk.Tk()
    game = DeluxeCryptoCatcher(root, happy, sad)
    root.mainloop()

