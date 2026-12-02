import json
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

MODEL = "openai/gpt-oss-120b"
SYSTEM_PROMPT = "You are a friendly coding tutor. Keep answers short and clear."
HISTORY_FILE = "history.json"
MAX_MESSAGES = 2


def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return [{"role": "system", "content": SYSTEM_PROMPT}]


def save_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2, ensure_ascii=False)


def trim_history(history):
    return history[:1] + history[1:][-MAX_MESSAGES:]


history = load_history()

while True:
    user_input = input("You: ")
    if user_input.lower() in ("quit", "exit"):
        break
    if user_input == "/reset":
        history = history[:1]
        save_history(history)
        print("Conversation cleared.")
        continue

    history.append({"role": "user", "content": user_input})
    history = trim_history(history)

    print("Bot: ", end="", flush=True)
    reply = ""
    usage = None
    stream = client.chat.completions.create(
        model=MODEL,
        messages=history,
        stream=True,
    )
    for chunk in stream:
        if not chunk.choices:
            continue
        text = chunk.choices[0].delta.content or ""
        print(text, end="", flush=True)
        reply += text
        x = getattr(chunk, "x_groq", None)
        if x and getattr(x, "usage", None):
            usage = x.usage
    print()
    if usage:
        print(f"  [tokens: prompt={usage.prompt_tokens}, reply={usage.completion_tokens}, total={usage.total_tokens}]")

    history.append({"role": "assistant", "content": reply})
    save_history(history)