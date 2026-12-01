# Scol Console

A small web app that runs on your computer: upload a textbook PDF, let an AI turn each chapter into Scol
levels, review them in a phone that runs the **real Scol app**, approve them, and **publish** them into the
Scol app. (The folder is still called `studio/`.)

## Set up once

1. Install **Python 3.12** from python.org (on Windows, tick "Add python.exe to PATH") and **Git** from git-scm.com.
2. Get the console and start it. In a terminal (Windows: PowerShell):
   ```
   git clone https://github.com/Amaljith75/scol-console
   cd scol-console
   python -m venv studio/.venv
   studio/.venv/Scripts/pip install -r studio/requirements.txt      # Mac/Linux: studio/.venv/bin/pip
   studio/.venv/Scripts/python studio/server.py                      # Mac/Linux: studio/.venv/bin/python
   ```
   Open **http://localhost:8765**. Next time only the last line is needed (from the `scol-console` folder).
   To get console updates later: `git pull` in the same folder.
3. In the console, open the **Scol** page and do its three steps:
   1. **Sync from Scol**: brings in Scol's lesson checker and every published lesson, so new lessons follow the
      app's current format and fit beside what children already have.
   2. **Download the Scol app**: the real app for the browser (`scol-web.zip` from Scol's latest build). The phone
      on every lesson page then shows the lesson exactly as a child sees it.
   3. **GitHub token**, for publishing: on GitHub, Settings → Developer settings → Personal access tokens →
      Fine-grained tokens → Generate new token. Repository access: *Only select repositories* →
      **Amaljith75/scol**. Permissions → Repository permissions → **Contents: Read and write**. Copy the token
      (`github_pat_...`) and paste it on the Scol page. It stays on this computer only (`studio/data/`).
4. Open **AI Providers** and add one for text, for example the **Gemini (text)** preset with your Gemini API key
   (aistudio.google.com → Get API key). Optionally one for pictures.

## Turn a textbook into levels

1. **Textbooks** → *New textbook*: choose the PDF, board, class (1–10), subject and language. Pick the Text AI.
2. **Find chapters**, then **Convert all chapters**. These run in the background; the header shows progress and
   **History** lists every run with time and tokens.
3. Open a chapter, then a lesson. On the left you edit (blocks or raw text, pictures, "AI improve" with a note);
   on the right the **phone runs the real Scol app** with this lesson. **Save & check** runs Scol's own checker
   and reloads the phone. Pick a tutor above the phone to hear/see a different character.
4. When a lesson is right, press **Approve**. Only lessons with no problems can be approved; any edit removes approval.
5. **Publish to Scol** sends every *fully approved* chapter of the textbook into Scol (`content/` on GitHub) in one
   change. Scol then checks the lessons, builds them into the app and phones get the new levels the next time Scol
   opens with internet; no new APK is needed. Pictures still missing are drawn by Scol's "Make pictures" run.
   **Test build** does the same build on this computer only, without sending anything.

Before converting a new textbook, press **Sync from Scol** again, and after a new Scol build, **Update the Scol app**.

## Good to know

- Everything you make lives in `studio/data/` (not uploaded to GitHub): PDFs, projects, pictures, AI keys,
  the GitHub token, the downloaded app, jobs and the AI log. The repository is public, so keep it that way.
- The console listens on this computer only and has no login. Do not open it to the internet.
- Textbooks are copyrighted: lessons are written in our own words, and pictures are drawn new, never copied from
  the book.
- AI-written lessons start with `"verified": false`. A teacher and a fluent Malayalam reader should still check them.
- The old `app/` folder in this repository is a past copy of the app; the real app is
  github.com/Amaljith75/scol, which this console syncs from and publishes to.

## For developers

`python studio/test_studio.py` runs the tests (GitHub is faked in them). `studio/scol.py` is the link to Scol:
`sync()`, `get_phone()`, `preview_bundle()` (a textbook's lessons with Scol's, built by Scol's builder, served at
`/api/preview/<project>`), `publish()` (one commit through GitHub's Git Data API). The phone preview opens
`/phone/index.html?bundle=/api/preview/<project>&lesson=<id>&lang=..&tutor=..`, which the app's preview mode
(`app/lib/preview.dart` in Scol) reads.
