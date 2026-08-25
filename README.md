# Speech to Text

A desktop speech-to-text application built with Python and Tkinter. Users register and log in, then use a microphone button to record 5 seconds of audio and get it transcribed to text via Google's Speech Recognition API.

**Early project** — built in 2022 while learning Python. Kept as-is (including a plain local MySQL setup, no password hashing) to reflect where it started; later projects ([BINGO](https://github.com/Rimjhimkri/bingo-project), [Filmy Didi](https://github.com/Rimjhimkri/filmy-didi-bollywood-therapist-bot)) use proper auth, hashing, and OAuth.

## Structure

- `main.py` — app entry point, main window with Register / Log in / About navigation
- `Reg.py` — registration form, writes to a local MySQL `voice_system` database
- `Log.py`, `main1.py` — login flow and post-login screen with the mic button
- `micc.py` — the actual speech-to-text piece: records 5 seconds of audio and transcribes it with `speech_recognition` + Google's Speech API
- `About.py` — an in-app explainer on how speech recognition works

## Running it

Requires a local MySQL server with a `voice_system` database and an `info` table (name, email, mobile, password).

```
pip install -r requirements.txt
python main.py
```
