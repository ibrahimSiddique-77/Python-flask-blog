from flask import Flask, render_template, request, redirect, url_for, session
import random
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-key")

CHOICES = ["rock", "paper", "scissors"]

def decide_winner(player, computer):
    if player == computer:
        return "tie"
    winning_map = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper"
    }
    return "player" if winning_map[player] == computer else "computer"

@app.route("/")
def home():
    session.setdefault("score", {"player": 0, "computer": 0, "ties": 0})
    score = session["score"]
    return render_template("index.html", score=score)

@app.route("/play", methods=["POST"])
def play():
    player_choice = request.form.get("choice")
    computer_choice = random.choice(CHOICES)

    result = decide_winner(player_choice, computer_choice)

    if result == "player":
        session["score"]["player"] += 1
        message = "You win!"
    elif result == "computer":
        session["score"]["computer"] += 1
        message = "Computer wins!"
    else:
        session["score"]["ties"] += 1
        message = "It's a tie!"

    score = session["score"]
    return render_template("result.html",
                           player=player_choice,
                           computer=computer_choice,
                           message=message,
                           score=score)

@app.route("/reset")
def reset():
    session.pop("score", None)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
