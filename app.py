import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, render_template

BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "books.db"

SAMPLE_BOOKS = [
    ("Dune", "Frank Herbert", 1965),
    ("Neuromancer", "William Gibson", 1984),
    ("Foundation", "Isaac Asimov", 1951),
    ("I, Robot", "Isaac Asimov", 1950),
]

app = Flask(__name__)


def get_connection() -> sqlite3.Connection:
    """Open the database file; rows can be read by column name."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Create the books table and fill it with sample data if it is empty."""
    with closing(get_connection()) as conn:
        with conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    year INTEGER
                )
                """
            )
            count = conn.execute("SELECT COUNT(*) FROM books").fetchone()[0]
            if count == 0:
                conn.executemany(
                    "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
                    SAMPLE_BOOKS,
                )


@app.route("/")
def index() -> str:
    """Show all books, oldest first."""
    with closing(get_connection()) as conn:
        books = conn.execute(
            "SELECT title, author, year FROM books ORDER BY year"
        ).fetchall()
    return render_template("index.html", books=books)


if __name__ == "__main__":
    init_db()
    app.run(debug=True)