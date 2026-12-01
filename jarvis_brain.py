import os, subprocess, requests

API_KEY = os.environ["GEMINI_API_KEY"]
MODEL = "gemini-flash-latest"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"

def listen():
    r = subprocess.run(["termux-speech-to-text"], capture_output=True, text=True)
    return r.stdout.strip()

def speak(text):
    subprocess.run(["termux-tts-speak", text])

def ask(q):
    body = {
        "system_instruction": {"parts": [{"text": "You are Jarvis, a helpful voice assistant. Reply in 1-2 short sentences."}]},
        "contents": [{"role": "user", "parts": [{"text": q}]}],
    }
    r = requests.post(URL, headers={"x-goog-api-key": API_KEY}, json=body, timeout=30)
    r.raise_for_status()
    return r.json()["candidates"][0]["content"]["parts"][0]["text"]

while True:
    q = listen()
    if not q:
        continue
    if "stop" in q.lower():
        speak("Bye")
        break
    speak(ask(q))
