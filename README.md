# Flask Books

A small web app for keeping a list of books. Built with Python, Flask and SQLite.

![Screenshot](screenshot.png)

## Features

- Add a book with a title, an author and a year
- Server-side validation with clear error messages
- Books are stored in an SQLite database
- The list is sorted by year
- Safe SQL queries (placeholders) and automatic HTML escaping

## Requirements

- Python 3.10 or newer
- Flask

## How to run (Windows, PowerShell)

```
git clone https://github.com/stepan-kulakov/flask-books.git
cd flask-books
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install flask
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

The database file `books.db` is created automatically on the first run.

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Flask app: routes, database functions, validation |
| `templates/index.html` | Page template with the form and the book table |
| `.gitignore` | Keeps `.venv/`, `__pycache__/` and `books.db` out of Git |
| `screenshot.png` | Screenshot used in this README |

## How it works

1. `GET /` shows the form and the list of books.
2. `POST /` validates the submitted form on the server.
3. If the data is valid, the book is saved and the user is redirected back to `/` (POST-redirect-GET), so refreshing the page does not add the book twice.
4. If the data is not valid, the page is shown again with error messages.

## What I learned

- Flask routes with GET and POST
- Jinja templates
- SQLite with parameterized queries
- Input validation
- Working with Git and GitHub