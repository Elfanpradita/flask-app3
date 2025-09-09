from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Flask on DigitalOcean Free Tier 🚀"

@app.route("/about")
def about():
    return "This is the about page!"

if __name__ == "__main__":
    # Gunakan PORT dari env agar kompatibel di DO
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
