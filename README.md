# Simple URL Shortener

This is a minimal Flask-based URL shortener using SQLite.

Quick start:

1. Create a virtualenv and install deps:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Run the app:

```bash
python app.py
```

3. Open http://127.0.0.1:5000/ to use the frontend, or POST JSON to `/api/shorten`.
