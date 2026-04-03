 Mindspace — Student Mental Health Peer Support Platform
A real, live, AI-powered anonymous peer support community built by students, for students.

<img width="919" height="472" alt="liveimage mindspace" src="https://github.com/user-attachments/assets/0b8d8268-3e05-4f68-93d7-ac360475c2f1" />

____________________________
 About
Mindspace is a full-stack web application designed to support university students' mental health through anonymous peer support. Students can share how they feel, support each other, explore wellbeing resources, and celebrate wins — all without creating an account or revealing their identity.
This project was built as a personal portfolio project by a 3rd year BEng Computing student, combining software engineering, database design, AI integration and real-world deployment.
 Live at: mindspace.pythonanywhere.com
 
________________________________________
  Why I Built This

As a university student, I personally experience the pressures 
of student life — exam stress, loneliness, feeling overwhelmed 
and not knowing where to turn. Like many students, I found it 
difficult to seek help openly. The fear of judgement, the 
awkwardness of asking for support — it stops so many people 
from getting the help they need.

I built Mindspace because I wanted to create the platform I 
wished existed. A place where anyone can share how they feel 
without fear, find support from people who genuinely understand, 
and access real resources — all anonymously.

 My Vision for the Future

Mindspace started as a student project, but my vision is bigger 
than that. Mental health struggles are not just a student problem 
— they affect everyone. In the future I want to:

-  Expand Mindspace beyond students to help anyone who is struggling
-  Add optional login with email verification for extra features
-  Build full multilingual translation to reach more people globally
-  Add anonymous wellbeing analytics to understand community needs
-  Partner with universities, NHS and mental health charities
-  Build a mobile app so support is always in your pocket
-  Use AI more deeply to provide personalised wellbeing journeys

Every single feature in MindSpace was built with one question 
in mind: *"Would someone struggling at 2am actually use this?"*

This project is close to my heart — and I intend to keep building it. 💚

________________________________________
 Key Features
 Anonymous Forum
•	Post and reply completely anonymously — assigned a random animal name automatically
•	No account, no login, no personal data collected
•	Category tags: Exam Stress, Loneliness, Finances, Relationships, Self-Care, Anxiety
 AI-Powered Support
•	Groq LLaMA3 AI generates personalised, warm cheer-up messages for unanswered posts
•	Automatically triggered when a post receives no replies after 1 hour
•	Falls back gracefully if AI is unavailable
 Crisis Detection
•	Keyword-based detection identifies posts that may indicate distress
•	Automatically displays relevant crisis helplines (Samaritans, NHS, Shout)
•	Never intrusive — shown with warmth and care
 Multilingual Helplines
•	Welcome screen with 12 language options
•	Crisis helplines change dynamically based on selected country
•	Supports UK, US, India, Pakistan, UAE, China, France, Spain, Brazil, Germany, Poland, Romania
 Content Moderation
•	Automatic bad word filter — replaces offensive language with ***
•	Warning banner displayed on filtered posts
•	Warned posts automatically deleted after 72 hours
•	Admin panel for manual moderation
 Today's Win
•	Dedicated section for students to share positive moments
•	Community can send  cheers to celebrate each other
•	Encourages a balanced community — not just struggles
 Understand Your Emotions
•	8 clickable emotion cards (Anxious, Stressed, Lonely, Overwhelmed, Sad, Burnt Out, Angry, Happy)
•	Each emotion includes a detailed explanation, practical tips and professional resource links
 Explore & Thrive
•	8 content tabs with detailed wellbeing guides: 
o	 Self-Care, Healthy Diet,  Yoga & Exercise
o	 Music Healing, Fun Activities, Spiritual Healing
o	 Animal Healing, Stories, Facts & Quotes
•	Free YouTube links, NHS resources and professional links throughout
•	10 motivational stories with accordion expand
•	10 fun brain & wellbeing facts
•	8 motivational quotes
 Community Safety
•	Full Terms & Conditions page
•	Session-based post ownership (edit/delete your own posts)
•	Report system and admin moderation tools
•	GDPR-compliant — no personal data stored
________________________________________
Tech Stack
Layer	Technology
Backend	Python 3.13, Flask 3.0
Database	SQLite3
Frontend	HTML5, CSS3, Bootstrap 5, JavaScript
AI	Groq API (LLaMA3-8b)
Fonts	Google Fonts (Fraunces, DM Sans)
Deployment	PythonAnywhere
Version Control	Git & GitHub
________________________________________
 Database Design
posts        → id, content, category, anon_name, anon_emoji, created_at, upvotes, is_flagged, is_warned
replies      → id, post_id (FK), content, anon_name, anon_emoji, created_at, upvotes
categories   → id, name, emoji, slug
resources    → id, name, description, url, emoji, bg_color
wins         → id, content, anon_name, anon_emoji, created_at, cheers
________________________________________
 Running Locally
Prerequisites
•	Python 3.8+
•	A free Groq API key (for AI features)
Installation
# 1. Clone the repository
git clone https://github.com/khushi22222/mindspace.git
cd mindspace

# 2. Install dependencies
pip install flask groq python-dotenv

# 3. Create your .env file
touch .env
Add these to your .env file:
GROQ_API_KEY=your_groq_api_key_here
SECRET_KEY=your_secret_key_here
ADMIN_PASSWORD=your_admin_password_here
# 4. Run the app
python app.py

# 5. Visit in your browser
# http://127.0.0.1:5000
 The app works without a Groq API key — AI cheer-up messages will fall back to a default message.
________________________________________
Project Structure
mindspace/
│
├── app.py                  ← Main Flask application & all routes
├── database.py             ← Database setup, connection & seeding
├── requirements.txt        ← Python dependencies
├── .env                    ← Secret keys (not committed to Git)
├── .env.example            ← Template for environment variables
│
├── templates/              ← HTML pages (Jinja2 templating)
│   ├── base.html           ← Shared navbar, footer & scripts
│   ├── home.html           ← Main forum feed
│   ├── post.html           ← Single post with replies
│   ├── new_post.html       ← Create new post form
│   ├── edit_post.html      ← Edit post form
│   ├── todays_win.html     ← Today's Win page
│   ├── emotions.html       ← Emotion picker & guides
│   ├── explore.html        ← Explore & Thrive (8 tabs)
│   ├── welcome.html        ← Welcome flow (language + T&C)
│   ├── terms.html          ← Terms & Conditions
│   └── admin_login.html    ← Admin panel login
│
└── static/
    └── style.css           ← All custom styling
________________________________________
 Deployment
This app is deployed on PythonAnywhere (free tier):
•	Live URL: mindspace.pythonanywhere.com
•	Auto-renews monthly (free plan requires monthly login to keep active)
________________________________________
 Future Development
•	 Optional email verification with OTP (planned v2)
•	 Full multilingual translation using Flask-Babel (planned v3)
•	 Anonymous wellbeing trend analytics dashboard
•	 Progressive Web App (PWA) for mobile installation
•	 Anonymous notification system for post replies
________________________________________
 Disclaimer
Mindspace is a student portfolio project built for educational purposes. It is not a substitute for professional mental health support. If you are struggling, please contact:
•	🇬🇧 Samaritans: 116 123 (free, 24/7)
•	🇬🇧 Shout: Text SHOUT to 85258
•	🇬🇧 NHS 111: For urgent mental health support
________________________________________
 Author
Built with 💚 by a 3rd Year BEng Computing Student
Live demo: mindspace.pythonanywhere.com
GitHub: github.com/khushi22222/mindspace
________________________________________
This project demonstrates full-stack web development, database design, AI API integration, content moderation, deployment and security best practices.
 
