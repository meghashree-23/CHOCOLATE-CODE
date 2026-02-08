from flask import Flask, render_template_string
import random

app = Flask(__name__)

chocolate_messages = [
    "Life is sweeter with chocolate 🍫",
    "You melt my heart like chocolate ❤️",
    "Chocolate: a hug in every bite 😋",
    "All you need is love… and chocolate!",
    "Happiness is handmade with chocolate ✨"
]

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Happy Chocolate Day</title>
    <style>
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background-color: #4b2e2e;
            color: white;
            text-align: center;
            transition: background-color 0.5s;
        }
        .hero {
            height: 70vh;
            background-image: url('https://images.unsplash.com/photo-1548907040-4baa42d10919');
            background-size: cover;
            background-position: center;
            position: relative;
        }
        .overlay {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            background: rgba(0,0,0,0.5);
            padding: 30px;
            border-radius: 15px;
        }
        h1 {
            font-size: 3em;
        }
        .section {
            padding: 40px 20px;
        }
        button {
            padding: 12px 20px;
            margin: 10px;
            border: none;
            border-radius: 20px;
            cursor: pointer;
            font-size: 1em;
        }
        .card {
            background: white;
            color: #3b1f1f;
            padding: 20px;
            border-radius: 15px;
            display: inline-block;
            font-size: 1.2em;
        }
        footer {
            background: #2a1414;
            padding: 20px;
            font-size: 0.9em;
        }
    </style>
</head>
<body>

    <!-- Hero Section -->
    <div class="hero">
        <div class="overlay">
            <h1>Happy Chocolate Day 🍫</h1>
            <p>Because happiness melts slowly</p>
        </div>
    </div>

    <!-- Mood Selector -->
    <div class="section">
        <h2>Choose Your Chocolate Mood</h2>
        <button onclick="setMood('dark')">Dark Chocolate</button>
        <button onclick="setMood('milk')">Milk Chocolate</button>
        <button onclick="setMood('white')">White Chocolate</button>
        <p id="moodText">Pick a chocolate to change the mood ✨</p>
    </div>

    <!-- Message Section -->
    <div class="section">
        <h2>Sweet Chocolate Message</h2>
        <div class="card">{{ message }}</div>
    </div>

    <!-- Footer -->
    <footer>
        Chocolate visuals generated using AI prompts<br>
        <small>Example prompt: "Aesthetic close-up of melting chocolate, warm lighting, realistic"</small>
    </footer>

    <script>
        function setMood(type) {
            let text = document.getElementById("moodText");
            if (type === "dark") {
                document.body.style.backgroundColor = "#3b1f1f";
                text.innerText = "Bold and rich dark chocolate 🍫";
            } else if (type === "milk") {
                document.body.style.backgroundColor = "#6f4e37";
                text.innerText = "Smooth and sweet milk chocolate 😍";
            } else {
                document.body.style.backgroundColor = "#f5e6cc";
                text.innerText = "Soft and creamy white chocolate 🤍";
            }
        }
    </script>

</body>
</html>
"""

@app.route("/")
def home():
    message = random.choice(chocolate_messages)
    return render_template_string(HTML_PAGE, message=message)

if __name__ == "__main__":
    app.run(debug=True)