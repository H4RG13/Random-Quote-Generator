from flask import Flask, render_template
import random

app = Flask(__name__)

# A list of quotes
quotes = [
    "Believe you can and you're halfway there.",
    "Keep going. Everything you need will come to you at the perfect time.",
    "Dream big and dare to fail.",
    "Stay positive, work hard, make it happen.",
    "Your limitation—it's only your imagination.",
    "Tukhang Datebayoowww."
]

@app.route("/")
def index():
    # Pick a random quote
    quote = random.choice(quotes)
    return render_template("index.html", quote=quote)

if __name__ == "__main__":
    app.run(debug=True)
