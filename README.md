# Gemini Chatbot

A simple web-based chatbot built with Flask and Google's Gemini API.

**My GitHub repo link:** _(add your repo link here once you've pushed it — see Step 5 below)_

---

## Project structure

```
gemini-chatbot/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── static/
│   └── style.css
└── templates/
    └── index.html
```

---

## Step 1 — Get a Gemini API key

1. Go to https://aistudio.google.com/app/apikey
2. Sign in with your Google account.
3. Click **Create API key** and copy it.

---

## Step 2 — Set up the project locally

```bash
# 1. Create a folder and move into it (or unzip the project you were given)
mkdir gemini-chatbot
cd gemini-chatbot

# 2. Create a virtual environment
python -m venv venv

# 3. Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt
```

---

## Step 3 — Add your API key

1. Copy `.env.example` to a new file called `.env`:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` and paste your real key:
   ```
   GEMINI_API_KEY=AIza...your_actual_key...
   ```
3. **Never commit `.env`** — it's already listed in `.gitignore` so Git will ignore it automatically.

---

## Step 4 — Run it locally

```bash
python app.py
```

Open your browser at **http://127.0.0.1:5000** and start chatting.

---

## Step 5 — Deploy the code to GitHub

1. Create a new empty repository on GitHub (no README/license, since you already have files) — e.g. `gemini-chatbot`.
2. Back in your project folder, run:

```bash
git init
git add .
git commit -m "Initial commit: Gemini chatbot"
git branch -M main
git remote add origin https://github.com/<your-username>/gemini-chatbot.git
git push -u origin main
```

3. Your repo link will be:
   ```
   https://github.com/<your-username>/gemini-chatbot
   ```
   Paste that link into whatever file you're collecting links in.

---

## Notes

- The chat history is kept in memory and resets when the server restarts (fine for a simple demo).
- If `gemini-1.5-flash` isn't available on your account, check https://aistudio.google.com/ for the current list of model names and update `MODEL_NAME` in `app.py`.
- For a public deployment (not just local), you could later host this on Render, Railway, or PythonAnywhere — just remember to set `GEMINI_API_KEY` as an environment variable on that platform instead of using a `.env` file.
