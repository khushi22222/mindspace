from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from database import get_db, init_db
from datetime import datetime, timedelta
from dotenv import load_dotenv
from groq import Groq
import random
import os
import re

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "mindspace-secret-2026")
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "mindspace-admin-2026")

ANON_NAMES = [
    ("🐻", "Anonymous Bear"), ("🦊", "Anonymous Fox"),
    ("🐢", "Anonymous Turtle"), ("🦋", "Anonymous Butterfly"),
    ("🐨", "Anonymous Koala"), ("🦁", "Anonymous Lion"),
    ("🐼", "Anonymous Panda"), ("🦉", "Anonymous Owl"),
    ("🐸", "Anonymous Frog"), ("🐧", "Anonymous Penguin"),
]

CRISIS_KEYWORDS = [
    "can't cope", "cannot cope", "end it", "give up",
    "hopeless", "no point", "want to die", "kill myself",
    "can't go on", "disappear", "worthless"
]

# ── Bad word filter ───────────────────────────────────────────────────────────
BAD_WORDS = [
    "fuck", "shit", "bitch", "bastard", "asshole", "arsehole",
    "cunt", "dick", "cock", "pussy", "nigger", "nigga", "faggot",
    "retard", "whore", "slut", "prick", "twat", "wanker", "idiot",
    "stupid", "moron", "loser", "ugly", "fat", "hate you", "kill you",
    "shut up", "go die", "kys", "racist", "sexist"
]

def filter_bad_words(text):
    """Replace bad words with *** and return filtered text + warning flag."""
    filtered = text
    found_bad = False
    for word in BAD_WORDS:
        pattern = re.compile(re.escape(word), re.IGNORECASE)
        if pattern.search(filtered):
            found_bad = True
            filtered = pattern.sub("*" * len(word), filtered)
    return filtered, found_bad

EMOTIONS = [
    {
        "name": "Anxious", "slug": "anxious", "emoji": "😰",
        "bg": "#e0f2fe", "tagline": "Heart racing, mind overthinking",
        "description": "Anxiety is your brain's alarm system going off — sometimes when there's no real danger. It's incredibly common among students, especially around exams and deadlines. You're not going crazy, your brain is just trying to protect you.",
        "tips": [
            "Try the 5-4-3-2-1 grounding technique: name 5 things you see, 4 you can touch, 3 you hear, 2 you smell, 1 you taste",
            "Box breathing: breathe in for 4 seconds, hold 4, out 4, hold 4 — repeat 4 times",
            "Write down your worries — getting them out of your head and onto paper helps",
            "Limit caffeine, it makes anxiety worse",
            "Talk to someone — even texting a friend helps"
        ],
        "resources": [
            {"name": "NHS Anxiety Guide", "url": "https://www.nhs.uk/mental-health/feelings-symptoms-behaviours/feelings-and-symptoms/anxiety-fear-panic/", "emoji": "🏥", "desc": "Free NHS advice"},
            {"name": "Student Minds", "url": "https://www.studentminds.org.uk", "emoji": "🎓", "desc": "Student specific support"},
            {"name": "Samaritans", "url": "https://www.samaritans.org", "emoji": "📞", "desc": "116 123 · Free · 24/7"},
        ]
    },
    {
        "name": "Stressed", "slug": "stressed", "emoji": "😤",
        "bg": "#fef3c7", "tagline": "Too much, too little time",
        "description": "Stress is your body's response to pressure. A little stress can actually motivate you, but too much for too long is harmful. Student life brings unique stressors — deadlines, finances, relationships — and it all adds up.",
        "tips": [
            "Break big tasks into tiny steps — just focus on the next ONE thing",
            "Use the Pomodoro technique: 25 mins work, 5 mins break",
            "Move your body — even a 10 minute walk resets your stress levels",
            "Say no to things that aren't essential right now",
            "Sleep is not optional — sleep deprivation makes stress 10x worse"
        ],
        "resources": [
            {"name": "Every Mind Matters", "url": "https://www.nhs.uk/every-mind-matters/", "emoji": "🧠", "desc": "NHS stress tips"},
            {"name": "Student Minds", "url": "https://www.studentminds.org.uk", "emoji": "🎓", "desc": "Student specific support"},
            {"name": "Shout", "url": "https://giveusashout.org", "emoji": "📱", "desc": "Text SHOUT to 85258"},
        ]
    },
    {
        "name": "Lonely", "slug": "lonely", "emoji": "🫂",
        "bg": "#fce7f3", "tagline": "Disconnected and on your own",
        "description": "Loneliness at university is more common than you think — even when surrounded by people. It's the feeling of not being truly understood or connected. Moving away from home, starting over socially, it's genuinely hard and your feelings are valid.",
        "tips": [
            "Join one society or club — even online ones count",
            "Say yes to small things: a coffee, a study session, a walk",
            "Reach out to someone you haven't spoken to in a while",
            "Volunteer — helping others is one of the fastest ways to feel connected",
            "Remember: everyone is performing confidence, most people feel the same"
        ],
        "resources": [
            {"name": "Student Minds", "url": "https://www.studentminds.org.uk", "emoji": "🎓", "desc": "Loneliness at uni guide"},
            {"name": "Mind UK", "url": "https://www.mind.org.uk", "emoji": "💬", "desc": "mind.org.uk"},
            {"name": "Samaritans", "url": "https://www.samaritans.org", "emoji": "📞", "desc": "116 123 · Free · 24/7"},
        ]
    },
    {
        "name": "Overwhelmed", "slug": "overwhelmed", "emoji": "😵",
        "bg": "#ede9fe", "tagline": "Too much all at once",
        "description": "Overwhelm happens when demands exceed your capacity to cope. It can make you freeze completely — unable to start anything, even though everything feels urgent. This is your brain going into protection mode, not you being weak or lazy.",
        "tips": [
            "Stop and breathe first — you cannot think clearly when overwhelmed",
            "Write EVERYTHING down that is in your head — empty your mental RAM",
            "Pick just ONE thing from that list and do only that",
            "Ask for an extension if you need one — lecturers are human too",
            "Talk to your university student support service"
        ],
        "resources": [
            {"name": "NHS Mental Health", "url": "https://www.nhs.uk/mental-health/", "emoji": "🏥", "desc": "nhs.uk/mental-health"},
            {"name": "Papyrus", "url": "https://www.papyrus-uk.org", "emoji": "🌸", "desc": "0800 068 4141"},
            {"name": "Shout", "url": "https://giveusashout.org", "emoji": "📱", "desc": "Text SHOUT to 85258"},
        ]
    },
    {
        "name": "Sad", "slug": "sad", "emoji": "😢",
        "bg": "#dbeafe", "tagline": "Low, heavy and tearful",
        "description": "Sadness is a natural emotion, but when it sticks around for weeks and affects your daily life, it could be depression. Both are valid and both deserve care. You don't have to explain or justify feeling sad — sometimes life is just hard.",
        "tips": [
            "Allow yourself to feel it — suppressing sadness makes it worse",
            "Get outside and into daylight — even cloudy daylight helps your mood",
            "Do one small thing you normally enjoy, even if you do not feel like it",
            "Eat something nourishing — your brain needs fuel",
            "If it is lasting more than 2 weeks, please talk to your GP"
        ],
        "resources": [
            {"name": "NHS Depression", "url": "https://www.nhs.uk/mental-health/conditions/depression/", "emoji": "🏥", "desc": "NHS depression guide"},
            {"name": "Mind UK", "url": "https://www.mind.org.uk", "emoji": "💬", "desc": "mind.org.uk"},
            {"name": "Samaritans", "url": "https://www.samaritans.org", "emoji": "📞", "desc": "116 123 · Free · 24/7"},
        ]
    },
    {
        "name": "Burnt Out", "slug": "burnt-out", "emoji": "😴",
        "bg": "#dcfce7", "tagline": "Exhausted and running on empty",
        "description": "Burnout is what happens when stress goes on for too long without recovery. You feel completely empty — no motivation, no energy, no care. Rest is not laziness, it is survival.",
        "tips": [
            "Rest without guilt — burnout requires actual rest, not just sleep",
            "Reduce your commitments temporarily — drop the non-essentials",
            "Stop comparing your output to others — you are not a machine",
            "Spend time in nature, it genuinely restores mental energy",
            "Talk to your university about mitigating circumstances if needed"
        ],
        "resources": [
            {"name": "Every Mind Matters", "url": "https://www.nhs.uk/every-mind-matters/", "emoji": "🧠", "desc": "NHS self-care plans"},
            {"name": "Student Minds", "url": "https://www.studentminds.org.uk", "emoji": "🎓", "desc": "Burnout at uni guide"},
            {"name": "Mind UK", "url": "https://www.mind.org.uk", "emoji": "💬", "desc": "mind.org.uk"},
        ]
    },
    {
        "name": "Angry", "slug": "angry", "emoji": "😠",
        "bg": "#fee2e2", "tagline": "Frustrated and fired up",
        "description": "Anger is valid — it usually signals that something feels unfair or that a boundary has been crossed. The issue is not feeling angry, it is what we do with it.",
        "tips": [
            "Remove yourself from the situation before reacting",
            "Exercise is one of the best anger outlets — run it out",
            "Write an angry letter you never send — get it all out",
            "Try to identify what is underneath the anger — often it is hurt or fear",
            "Give yourself time before responding to messages when angry"
        ],
        "resources": [
            {"name": "Mind UK", "url": "https://www.mind.org.uk", "emoji": "💬", "desc": "Dealing with anger"},
            {"name": "NHS Anger", "url": "https://www.nhs.uk/mental-health/feelings-symptoms-behaviours/feelings-and-symptoms/anger/", "emoji": "🏥", "desc": "NHS anger management"},
            {"name": "Shout", "url": "https://giveusashout.org", "emoji": "📱", "desc": "Text SHOUT to 85258"},
        ]
    },
    {
        "name": "Happy", "slug": "happy", "emoji": "😊",
        "bg": "#fef9c3", "tagline": "Good vibes — let us keep them going!",
        "description": "You are feeling good — and that is worth celebrating! Good mental health is not just about managing the bad times, it is also about nurturing the good ones.",
        "tips": [
            "Write down 3 things you are grateful for today",
            "Share your good mood — happiness is contagious",
            "Do something kind for someone else — it amplifies your happiness",
            "Save this feeling — note what led to it so you can recreate it",
            "Use this energy to tackle something you have been putting off!"
        ],
        "resources": [
            {"name": "Every Mind Matters", "url": "https://www.nhs.uk/every-mind-matters/", "emoji": "🧠", "desc": "Maintain your wellbeing"},
            {"name": "Today's Win", "url": "/wins", "emoji": "☀️", "desc": "Share your good day!"},
            {"name": "Student Minds", "url": "https://www.studentminds.org.uk", "emoji": "🎓", "desc": "Thriving at uni"},
        ]
    },
]

# ── Auto delete posts older than 72 hours that were warned ──────────────────
def auto_delete_old_warned_posts():
    db_conn = get_db()
    cutoff = (datetime.now() - timedelta(hours=72)).strftime('%Y-%m-%d %H:%M:%S')
    old_posts = db_conn.execute(
        'SELECT id FROM posts WHERE is_warned = 1 AND created_at < ?', (cutoff,)
    ).fetchall()
    for post in old_posts:
        db_conn.execute('DELETE FROM replies WHERE post_id = ?', (post['id'],))
        db_conn.execute('DELETE FROM posts WHERE id = ?', (post['id'],))
    db_conn.commit()

# ─────────────────────────────────────────────
def get_random_anon():
    return random.choice(ANON_NAMES)

def is_crisis_post(text):
    return any(keyword in text.lower() for keyword in CRISIS_KEYWORDS)

def needs_cheerup(post):
    posted_at = datetime.strptime(post["created_at"], "%Y-%m-%d %H:%M:%S")
    return post["reply_count"] == 0 and posted_at < datetime.now() - timedelta(hours=1)

def get_ai_cheerup(post_content, category):
    try:
        response = groq_client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {"role": "system", "content": """You are a warm, caring peer support companion for university students.
                Write a SHORT, genuine, human-feeling message (2-3 sentences max) for a student who posted something but got no replies yet.
                Sound like a caring friend. Be warm and encouraging. Reference what they said.
                Never use clinical language. End with one small tip. Keep under 50 words."""},
                {"role": "user", "content": f"A student posted this under '{category}': '{post_content}'. Write them a warm cheer-up message."}
            ],
            max_tokens=100, temperature=0.8
        )
        return response.choices[0].message.content.strip()
    except:
        return "You are not alone in feeling this way — so many students go through exactly this. Someone will reply soon. You have already shown strength just by sharing 💚"

def enrich_posts(posts):
    posts = [dict(p) for p in posts]
    for post in posts:
        post["show_crisis"] = is_crisis_post(post["content"])
        post["show_cheerup"] = needs_cheerup(post)
        post["ai_cheerup"] = get_ai_cheerup(post["content"], post["category"]) if post["show_cheerup"] else None
        post["can_edit"] = post["id"] in session.get("my_posts", [])
        post["is_warned"] = post.get("is_warned", 0)
    return posts

# ─────────────────────────────────────────────
# ROUTES
# ─────────────────────────────────────────────

@app.route("/welcome")
def welcome():
    return render_template("welcome.html")


@app.route("/")
def home():
    db = get_db()
    category = request.args.get("category", "all")
    sort = request.args.get("sort", "latest")
    search = request.args.get("q", "").strip()

    if search:
        if category == "all":
            posts = db.execute("SELECT p.*, COUNT(r.id) as reply_count FROM posts p LEFT JOIN replies r ON r.post_id = p.id WHERE p.content LIKE ? GROUP BY p.id", (f"%{search}%",)).fetchall()
        else:
            posts = db.execute("SELECT p.*, COUNT(r.id) as reply_count FROM posts p LEFT JOIN replies r ON r.post_id = p.id WHERE p.content LIKE ? AND p.category = ? GROUP BY p.id", (f"%{search}%", category)).fetchall()
    elif category == "all":
        posts = db.execute("SELECT p.*, COUNT(r.id) as reply_count FROM posts p LEFT JOIN replies r ON r.post_id = p.id GROUP BY p.id").fetchall()
    else:
        posts = db.execute("SELECT p.*, COUNT(r.id) as reply_count FROM posts p LEFT JOIN replies r ON r.post_id = p.id WHERE p.category = ? GROUP BY p.id", (category,)).fetchall()

    # Auto delete warned posts older than 72 hours
    auto_delete_old_warned_posts()
    posts = enrich_posts(posts)
    if sort == "top":
        posts.sort(key=lambda x: x["upvotes"], reverse=True)
    else:
        posts.sort(key=lambda x: x["created_at"], reverse=True)

    categories = db.execute("SELECT * FROM categories").fetchall()
    resources = db.execute("SELECT * FROM resources").fetchall()
    stats = {
        "posts": db.execute("SELECT COUNT(*) FROM posts").fetchone()[0],
        "replies": db.execute("SELECT COUNT(*) FROM replies").fetchone()[0],
    }
    return render_template("home.html", posts=posts, categories=categories, resources=resources,
        stats=stats, current_category=category, current_sort=sort, search=search,
        result_count=len(posts) if search else None,
        is_admin=session.get("is_admin", False))


@app.route("/post/new", methods=["GET", "POST"])
def new_post():
    db = get_db()
    categories = db.execute("SELECT * FROM categories").fetchall()
    warning = None
    if request.method == "POST":
        content = request.form.get("content", "").strip()
        category = request.form.get("category", "").strip()
        emoji, anon_name = get_random_anon()
        if content and category:
            # Filter bad words
            filtered_content, had_bad_words = filter_bad_words(content)
            if had_bad_words:
                warning = "⚠️ Some words in your post were filtered to keep MindSpace a safe space. Please be kind 💚"
            is_warned = 1 if had_bad_words else 0
            db.execute("INSERT INTO posts (content, category, anon_name, anon_emoji, created_at, upvotes, is_warned) VALUES (?, ?, ?, ?, ?, 0, ?)",
                (filtered_content, category, anon_name, emoji, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), is_warned))
            db.commit()
            # Save post ID to session so user can edit/delete it
            post_id = db.execute("SELECT last_insert_rowid()").fetchone()[0]
            if "my_posts" not in session:
                session["my_posts"] = []
            session["my_posts"] = session["my_posts"] + [post_id]
            if warning:
                return render_template("new_post.html", categories=categories, warning=warning)
            return redirect(url_for("home"))
    return render_template("new_post.html", categories=categories, warning=warning)


@app.route("/post/<int:post_id>")
def view_post(post_id):
    db = get_db()
    post = db.execute("SELECT p.*, COUNT(r.id) as reply_count FROM posts p LEFT JOIN replies r ON r.post_id = p.id WHERE p.id = ? GROUP BY p.id", (post_id,)).fetchone()
    if not post:
        return redirect(url_for("home"))
    post = dict(post)
    post["show_crisis"] = is_crisis_post(post["content"])
    post["show_cheerup"] = needs_cheerup(post)
    post["ai_cheerup"] = get_ai_cheerup(post["content"], post["category"]) if post["show_cheerup"] else None
    post["can_edit"] = post["id"] in session.get("my_posts", [])
    replies = db.execute("SELECT * FROM replies WHERE post_id = ? ORDER BY upvotes DESC, created_at ASC", (post_id,)).fetchall()
    replies = [dict(r) for r in replies]
    for reply in replies:
        reply["can_delete"] = reply["id"] in session.get("my_replies", [])
    resources = db.execute("SELECT * FROM resources").fetchall()
    return render_template("post.html", post=post, replies=replies, resources=resources,
        is_admin=session.get("is_admin", False))


@app.route("/post/<int:post_id>/edit", methods=["GET", "POST"])
def edit_post(post_id):
    db = get_db()
    # Only allow if user owns post or is admin
    if post_id not in session.get("my_posts", []) and not session.get("is_admin"):
        return redirect(url_for("home"))
    post = db.execute("SELECT * FROM posts WHERE id = ?", (post_id,)).fetchone()
    if not post:
        return redirect(url_for("home"))
    categories = db.execute("SELECT * FROM categories").fetchall()
    warning = None
    if request.method == "POST":
        content = request.form.get("content", "").strip()
        category = request.form.get("category", "").strip()
        if content and category:
            filtered_content, had_bad_words = filter_bad_words(content)
            if had_bad_words:
                warning = "⚠️ Some words were filtered to keep MindSpace a safe space 💚"
            db.execute("UPDATE posts SET content = ?, category = ? WHERE id = ?",
                (filtered_content, category, post_id))
            db.commit()
            return redirect(url_for("view_post", post_id=post_id))
    return render_template("edit_post.html", post=post, categories=categories, warning=warning)


@app.route("/post/<int:post_id>/delete", methods=["POST"])
def delete_post(post_id):
    db = get_db()
    if post_id not in session.get("my_posts", []) and not session.get("is_admin"):
        return redirect(url_for("home"))
    db.execute("DELETE FROM replies WHERE post_id = ?", (post_id,))
    db.execute("DELETE FROM posts WHERE id = ?", (post_id,))
    db.commit()
    # Remove from session
    if "my_posts" in session:
        session["my_posts"] = [p for p in session["my_posts"] if p != post_id]
    return redirect(url_for("home"))


@app.route("/reply/<int:reply_id>/delete", methods=["POST"])
def delete_reply(reply_id):
    db = get_db()
    reply = db.execute("SELECT * FROM replies WHERE id = ?", (reply_id,)).fetchone()
    if not reply:
        return redirect(url_for("home"))
    post_id = reply["post_id"]
    if reply_id not in session.get("my_replies", []) and not session.get("is_admin"):
        return redirect(url_for("view_post", post_id=post_id))
    db.execute("DELETE FROM replies WHERE id = ?", (reply_id,))
    db.commit()
    return redirect(url_for("view_post", post_id=post_id))


@app.route("/post/<int:post_id>/reply", methods=["POST"])
def add_reply(post_id):
    db = get_db()
    content = request.form.get("content", "").strip()
    emoji, anon_name = get_random_anon()
    if content:
        filtered_content, _ = filter_bad_words(content)
        db.execute("INSERT INTO replies (post_id, content, anon_name, anon_emoji, created_at, upvotes) VALUES (?, ?, ?, ?, ?, 0)",
            (post_id, filtered_content, anon_name, emoji, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        db.commit()
        reply_id = db.execute("SELECT last_insert_rowid()").fetchone()[0]
        if "my_replies" not in session:
            session["my_replies"] = []
        session["my_replies"] = session["my_replies"] + [reply_id]
    return redirect(url_for("view_post", post_id=post_id))


@app.route("/post/<int:post_id>/upvote", methods=["POST"])
def upvote_post(post_id):
    db = get_db()
    db.execute("UPDATE posts SET upvotes = upvotes + 1 WHERE id = ?", (post_id,))
    db.commit()
    return redirect(url_for("home"))


@app.route("/reply/<int:reply_id>/upvote", methods=["POST"])
def upvote_reply(reply_id):
    db = get_db()
    reply = db.execute("SELECT post_id FROM replies WHERE id = ?", (reply_id,)).fetchone()
    db.execute("UPDATE replies SET upvotes = upvotes + 1 WHERE id = ?", (reply_id,))
    db.commit()
    return redirect(url_for("view_post", post_id=reply["post_id"]))


# ── ADMIN ROUTES ──────────────────────────────────────────────────────────────
@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    error = None
    if request.method == "POST":
        password = request.form.get("password", "")
        if password == ADMIN_PASSWORD:
            session["is_admin"] = True
            return redirect(url_for("home"))
        else:
            error = "Wrong password!"
    return render_template("admin_login.html", error=error)


@app.route("/admin/logout")
def admin_logout():
    session.pop("is_admin", None)
    return redirect(url_for("home"))


# ── TODAY'S WIN ───────────────────────────────────────────────────────────────
@app.route("/wins", methods=["GET", "POST"])
def todays_win():
    db = get_db()
    if request.method == "POST":
        content = request.form.get("content", "").strip()
        emoji, anon_name = get_random_anon()
        if content:
            filtered_content, _ = filter_bad_words(content)
            db.execute("INSERT INTO wins (content, anon_name, anon_emoji, created_at, cheers) VALUES (?, ?, ?, ?, 0)",
                (filtered_content, anon_name, emoji, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
            db.commit()
        return redirect(url_for("todays_win"))
    wins = db.execute("SELECT * FROM wins ORDER BY created_at DESC").fetchall()
    return render_template("todays_win.html", wins=wins)


@app.route("/wins/<int:win_id>/cheer", methods=["POST"])
def upvote_win(win_id):
    db = get_db()
    db.execute("UPDATE wins SET cheers = cheers + 1 WHERE id = ?", (win_id,))
    db.commit()
    return redirect(url_for("todays_win"))


# ── EMOTIONS ──────────────────────────────────────────────────────────────────
@app.route("/emotions")
def emotions():
    return render_template("emotions.html", emotions=EMOTIONS, selected=None)


@app.route("/emotions/<slug>")
def emotion_detail(slug):
    selected = next((e for e in EMOTIONS if e["slug"] == slug), None)
    if not selected:
        return redirect(url_for("emotions"))
    return render_template("emotions.html", emotions=EMOTIONS, selected=selected)


# ── EXPLORE ───────────────────────────────────────────────────────────────────
@app.route("/explore")
def explore():
    return render_template("explore.html")


# ── TERMS ─────────────────────────────────────────────────────────────────────
@app.route("/terms")
def terms():
    return render_template("terms.html")


if __name__ == "__main__":
    init_db()
    app.run(debug=True)