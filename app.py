from flask import Flask

app = Flask(__name__)


@app.route("/")
def home() -> str:
    """Show the home page."""
    return "<h1>Hello from Flask</h1><p>My first web app.</p>"


if __name__ == "__main__":
    app.run(debug=True)