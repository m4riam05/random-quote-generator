from flask import Flask, render_template, jsonify, request
import random

app = Flask(__name__)

quotes = {
    "motivation": [
        {"text": "Push yourself, because no one else is going to do it for you.", "author": "Unknown"},
        {"text": "Great things never come from comfort zones.", "author": "Anonymous"}
    ],
    "success": [
        {"text": "Success is not final; failure is not fatal.", "author": "Winston Churchill"},
        {"text": "Don’t watch the clock; do what it does. Keep going.", "author": "Sam Levenson"}
    ],
    "life": [
        {"text": "Life is what happens when you're busy making other plans.", "author": "John Lennon"},
        {"text": "In the middle of difficulty lies opportunity.", "author": "Albert Einstein"}
    ]
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get-quote")
def get_quote():
    category = request.args.get("category", "motivation")
    quote = random.choice(quotes.get(category, quotes["motivation"]))
    return jsonify(quote)

if __name__ == "__main__":
    app.run(debug=True)