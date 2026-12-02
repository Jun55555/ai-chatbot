from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

response = client.chat.completions.create(
    model="openai/gpt-oss-500b",
    messages=[{"role": "user", "content": "Explain what an API is in 2 sentences."}],
)
print(response.choices[0].message.content)