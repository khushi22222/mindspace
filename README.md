# MindSpace 🧠

> An AI-powered mental health web platform for anonymous peer support — built and deployed by a solo developer.

**Live app:** [mindspace.pythonanywhere.com](https://mindspace.pythonanywhere.com/)

---

## What is MindSpace?

MindSpace is a full-stack web application where people can anonymously share their mental health experiences and receive both peer support and AI-generated responses. It was built with a focus on real-world usability, user privacy, and accessibility — including crisis detection and localised helpline resources for 12 countries.

---

## Features

- **Anonymous posting** — no account or personal data required to participate
- **AI-generated support responses** — powered by LLaMA3 via the Groq API
- **Crisis detection** — automatically identifies distress signals in posts and responds appropriately
- **Content moderation** — filters harmful or inappropriate content before it reaches other users
- **Multilingual support** — accessible to users across different languages
- **12 country helplines** — localised mental health crisis resources for users in 12 different countries
- **GDPR-aware design** — built with user privacy and data minimisation in mind

---

## Tech stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Database | SQLite |
| Frontend | HTML, CSS, Bootstrap |
| AI / LLM | LLaMA3 via Groq API |
| Deployment | PythonAnywhere |

---

## Screenshots

> <img width="897" height="475" alt="Screenshot 2026-04-08 220521" src="https://github.com/user-attachments/assets/8dbc33ad-624f-4561-86a9-fe20a5ead1fa" />

<img width="225" height="359" alt="Screenshot 2026-04-08 220551" src="https://github.com/user-attachments/assets/25a202f5-82cb-4313-a933-03d31c935aea" />

<img width="479" height="467" alt="Screenshot 2026-04-08 220900" src="https://github.com/user-attachments/assets/90d3865a-cddc-458b-90c5-dd945c87972d" />


<img width="470" height="478" alt="Screenshot 2026-04-08 220917" src="https://github.com/user-attachments/assets/72d8cfea-0028-49e4-8650-09d3d4944a15" />


---
<img width="222" height="246" alt="Screenshot 2026-04-08 221007" src="https://github.com/user-attachments/assets/1b15b525-ad41-4f2d-8150-0213ed2eebfb" />

## How to run locally

```bash
# Clone the repo
git clone https://github.com/khushi22222/mindspace.git
cd mindspace

# Install dependencies
pip install -r requirements.txt

# Add your Groq API key
export GROQ_API_KEY=your_key_here

# Run the app
python app.py
```

Then open `http://localhost:5000` in your browser.

---

## Project background

This was built as a solo project to explore the intersection of AI and mental health support. Key challenges included:

- Designing an AI response system that is supportive without replacing professional help
- Implementing crisis detection that triggers appropriate resources without being intrusive
- Building anonymous participation that still allows content moderation
- Deploying a production-ready app with real users in mind

---

## Author

**Rojina Dhami Kshetri**
3rd year BEng Computing student, Edinburgh Napier University
[GitHub](https://github.com/khushi22222) · rojinadhami63@gmail.com

---

*If you are in crisis, please reach out to a helpline in your country. MindSpace includes localised resources for 12 countries directly in the app.*
