# AI Chatbot

A command-line chatbot built with Python and the Groq API.

## Features
- Streaming replies
- Conversation memory saved to a JSON file
- History trimming to the last 20 messages
- Token usage display

## Setup
1. Clone the repo and create a virtual environment:
   python -m venv venv
   venv\Scripts\activate
2. Install dependencies:
   pip install groq python-dotenv
3. Create a `.env` file with your key (free at console.groq.com):
   GROQ_API_KEY=your_key_here
4. Run:
   python chat.py

## Commands
- `/reset` clears the conversation
- `quit` exits