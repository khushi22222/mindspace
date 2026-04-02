import sqlite3
from flask import g
import os

DATABASE = "mindspace.db"

def get_db():
    """Get database connection, creating one if it doesn't exist."""
    db = getattr(g, "_database", None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row  # lets us access columns by name
    return db

def init_db():
    """Create all tables and seed starter data if DB doesn't exist."""
    if os.path.exists(DATABASE):
        return  # already set up

    db = sqlite3.connect(DATABASE)

    db.executescript("""
        -- Posts table
        CREATE TABLE IF NOT EXISTS posts (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            content     TEXT NOT NULL,
            category    TEXT NOT NULL,
            anon_name   TEXT NOT NULL,
            anon_emoji  TEXT NOT NULL,
            created_at  TEXT NOT NULL,
            upvotes     INTEGER DEFAULT 0,
            is_flagged  INTEGER DEFAULT 0,
            is_warned   INTEGER DEFAULT 0
        );

        -- Wins table
        CREATE TABLE IF NOT EXISTS wins (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            content     TEXT NOT NULL,
            anon_name   TEXT NOT NULL,
            anon_emoji  TEXT NOT NULL,
            created_at  TEXT NOT NULL,
            cheers      INTEGER DEFAULT 0
        );

        -- Replies table
        CREATE TABLE IF NOT EXISTS replies (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            post_id     INTEGER NOT NULL,
            content     TEXT NOT NULL,
            anon_name   TEXT NOT NULL,
            anon_emoji  TEXT NOT NULL,
            created_at  TEXT NOT NULL,
            upvotes     INTEGER DEFAULT 0,
            FOREIGN KEY (post_id) REFERENCES posts(id)
        );

        -- Categories table
        CREATE TABLE IF NOT EXISTS categories (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT NOT NULL,
            emoji       TEXT NOT NULL,
            slug        TEXT NOT NULL
        );

        -- Resources table
        CREATE TABLE IF NOT EXISTS resources (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT NOT NULL,
            description TEXT NOT NULL,
            url         TEXT NOT NULL,
            emoji       TEXT NOT NULL,
            bg_color    TEXT NOT NULL
        );
    """)

    # ── Seed categories ──────────────────────────────────────
    categories = [
        ("Exam Stress",    "📚", "exam-stress"),
        ("Loneliness",     "🫂", "loneliness"),
        ("Finances",       "💸", "finances"),
        ("Relationships",  "💔", "relationships"),
        ("Self-Care Tips", "🌱", "self-care"),
        ("Anxiety",        "🌀", "anxiety"),
    ]
    db.executemany(
        "INSERT INTO categories (name, emoji, slug) VALUES (?, ?, ?)",
        categories
    )

    # ── Seed resources ───────────────────────────────────────
    resources = [
        ("Samaritans",          "Free · 24/7 · 116 123",            "https://www.samaritans.org",               "📞", "#fdeee9"),
        ("NHS Mental Health",   "nhs.uk/mental-health",             "https://www.nhs.uk/mental-health/",        "🏥", "#dbeafe"),
        ("Every Mind Matters",  "NHS self-care tips & plans",       "https://www.nhs.uk/every-mind-matters/",   "🧠", "#e0f2fe"),
        ("Student Minds",       "studentminds.org.uk",              "https://www.studentminds.org.uk",          "💬", "#ede9fe"),
        ("Shout",               "Text SHOUT to 85258",              "https://giveusashout.org",                 "📱", "#dcfce7"),
    ]
    db.executemany(
        "INSERT INTO resources (name, description, url, emoji, bg_color) VALUES (?, ?, ?, ?, ?)",
        resources
    )

    # ── Seed sample posts ────────────────────────────────────
    from datetime import datetime, timedelta
    now = datetime.now()

    posts = [
        (
            "I have 3 deadlines this week and I can't even start — is this normal?",
            "Exam Stress", "Anonymous Panda", "🐼",
            (now - timedelta(hours=2)).strftime("%Y-%m-%d %H:%M:%S"), 24
        ),
        (
            "Moving to a new city for uni — how did you guys make friends?",
            "Loneliness", "Anonymous Fox", "🦊",
            (now - timedelta(hours=5)).strftime("%Y-%m-%d %H:%M:%S"), 17
        ),
        (
            "Things that actually helped me get through exam season 🌱",
            "Self-Care Tips", "Anonymous Turtle", "🐢",
            (now - timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S"), 52
        ),
        (
            "I feel like I am falling behind everyone else in my course",
            "Anxiety", "Anonymous Koala", "🐨",
            (now - timedelta(hours=3)).strftime("%Y-%m-%d %H:%M:%S"), 5
        ),
    ]
    db.executemany(
        "INSERT INTO posts (content, category, anon_name, anon_emoji, created_at, upvotes) VALUES (?, ?, ?, ?, ?, ?)",
        posts
    )

    # ── Seed sample replies ──────────────────────────────────
    replies = [
        (1, "Yes completely normal! I felt the exact same way last semester. Try the Pomodoro technique — 25 mins work, 5 mins break. Genuinely changed everything for me.", "Anonymous Bear", "🐻", (now - timedelta(hours=1)).strftime("%Y-%m-%d %H:%M:%S"), 12),
        (1, "You're not lazy, you're overwhelmed. There's a difference. Be kind to yourself first 💚", "Anonymous Owl", "🦉", (now - timedelta(minutes=30)).strftime("%Y-%m-%d %H:%M:%S"), 8),
        (3, "The walk thing actually works — even just 10 minutes. Also turning my phone off completely during study sessions.", "Anonymous Lion", "🦁", (now - timedelta(hours=20)).strftime("%Y-%m-%d %H:%M:%S"), 19),
    ]
    db.executemany(
        "INSERT INTO replies (post_id, content, anon_name, anon_emoji, created_at, upvotes) VALUES (?, ?, ?, ?, ?, ?)",
        replies
    )

    db.commit()
    db.close()
    print("✅ Database initialised with starter data!")