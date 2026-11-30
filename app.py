import sqlite3
from contextlib import closing
from pathlib import Path
from typing import Optional

from flask import Flask, redirect, render_template, request, url_for

BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "books.db"

MAX_TEXT_LENGTH = 200
MIN_YEAR = 1
MAX_YEAR = 2100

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


def list_books() -> list[sqlite3.Row]:
    """Return all books, oldest first."""
    with closing(get_connection()) as conn:
        return conn.execute(
            "SELECT title, author, year FROM books ORDER BY year"
        ).fetchall()


def add_book(title: str, author: str, year: int) -> None:
    """Insert one book into the database."""
    with closing(get_connection()) as conn:
        with conn:
            conn.execute(
                "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
                (title, author, year),
            )


def validate_book(
    title: str, author: str, year_raw: str
) -> tuple[list[str], Optional[int]]:
    """Check the form values. Return a list of error messages and the year."""
    errors: list[str] = []
    year: Optional[int] = None

    if not title:
        errors.append("Title is required.")
    elif len(title) > MAX_TEXT_LENGTH:
        errors.append(f"Title must be at most {MAX_TEXT_LENGTH} characters.")

    if not author:
        errors.append("Author is required.")
    elif len(author) > MAX_TEXT_LENGTH:
        errors.append(f"Author must be at most {MAX_TEXT_LENGTH} characters.")

    if not year_raw:
        errors.append("Year is required.")
    else:
        try:
            year = int(year_raw)
        except ValueError:
            errors.append("Year must be a whole number.")
        else:
            if not MIN_YEAR <= year <= MAX_YEAR:
                errors.append(f"Year must be between {MIN_YEAR} and {MAX_YEAR}.")

    return errors, year


@app.route("/", methods=["GET", "POST"])
def index():
    """Show the books and handle the form for adding a new one."""
    errors: list[str] = []
    form = {"title": "", "author": "", "year": ""}

    if request.method == "POST":
        form = {
            "title": request.form.get("title", "").strip(),
            "author": request.form.get("author", "").strip(),
            "year": request.form.get("year", "").strip(),
        }
        errors, year = validate_book(form["title"], form["author"], form["year"])
        if not errors:
            add_book(form["title"], form["author"], year)
            return redirect(url_for("index"))

    return render_template(
        "index.html", books=list_books(), errors=errors, form=form
    )


if __name__ == "__main__":
    init_db()
    app.run(debug=True)