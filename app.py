from flask import Flask, render_template
import random

app = Flask(__name__)

# A list of motivational quotes with authors
quotes = [
    {
        "text": "Believe you can and you're halfway there.",
        "author": "Theodore Roosevelt"
    },
    {
        "text": "Keep going. Everything you need will come to you at the perfect time.",
        "author": "Unknown"
    },
    {
        "text": "Dream big and dare to fail.",
        "author": "Norman Vaughan"
    },
    {
        "text": "Stay positive, work hard, make it happen.",
        "author": "Unknown"
    },
    {
        "text": "Your limitation—it's only your imagination.",
        "author": "Unknown"
    },
    {
        "text": "The only way to do great work is to love what you do.",
        "author": "Steve Jobs"
    },
    {
        "text": "Success is not final, failure is not fatal.",
        "author": "Winston Churchill"
    },
    {
        "text": "Don't watch the clock; do what it does. Keep going.",
        "author": "Sam Levenson"
    }
]

@app.route("/")
def index():
    """Render the main page with a random quote."""
    quote = random.choice(quotes)
    return render_template("index.html", quote=quote)

@app.route("/api/quote")
def api_quote():
    """Return a random quote as JSON."""
    from flask import jsonify
    quote = random.choice(quotes)
    return jsonify(quote)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
