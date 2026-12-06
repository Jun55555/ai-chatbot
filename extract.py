import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()
MODEL = "openai/gpt-oss-120b"

SYSTEM = (
    "Extract order info from the message. Reply with ONLY valid JSON "
    "with keys: name, item, quantity (integer), city, deadline. "
    "Use null for any value that is not stated in the message. Never guess."
)

from pydantic import BaseModel, ValidationError

class Order(BaseModel):
    name: str | None = None
    item: str | None = None
    quantity: int | None = None
    city: str | None = None
    deadline: str | None = None

def extract(text, max_tries=3):
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": text},
    ]
    for attempt in range(1, max_tries + 1):
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            response_format={"type": "json_object"},
        )
        raw = response.choices[0].message.content
        try:
            return Order.model_validate_json(raw)
        except ValidationError as e:
            print(f"Attempt {attempt} failed: {e}")
            messages.append({"role": "assistant", "content": raw})
            messages.append({"role": "user", "content": f"That JSON was invalid: {e}. Reply with ONLY the corrected JSON."})
    return None

tests = [
    "Hi, I'm Ravi, I need 3 pizzas delivered to Kathmandu by 7pm Friday",
    "Sita here, please send two dozen momos to Pokhara tomorrow noon",
    "I want a burger",  # missing info: see what happens
]

for t in tests:
    print(t, "->", extract(t))
    print()