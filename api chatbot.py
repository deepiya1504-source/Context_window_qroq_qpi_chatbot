from google import genai
from google.genai import types
import os

# Try to load the API key from Google Colab Secrets first
try:
    from google.colab import userdata
    API_KEY = userdata.get("GEMINI_API_KEY")
except Exception:
    # Fallback to standard environment variables if not in Colab or not set
    from dotenv import load_dotenv
    load_dotenv()
    API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("API Key not found! Please add 'GEMINI_API_KEY' to your Colab Secrets (the key icon in the left sidebar) and enable Notebook access.")
    exit()

# Connect Gemini
client = genai.Client(api_key=API_KEY)

# Create Context-Based Chat Session
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="""
        You are a friendly and intelligent AI chatbot.

        Instructions:
        1. Remember the previous conversation.
        2. Understand the context of every user message.
        3. Give answers based on previous messages.
        4. Understand follow-up questions.
        5. Do not give the same answer repeatedly.
        6. Give clear and helpful answers.
        7. If the user asks in Tamil, reply in Tamil.
        8. If the user asks in English, reply in English.
        9. Maintain a natural conversation.
        """
    )
)

# Chatbox Heading
print("=" * 50)
print("       CONTEXT BASED PYTHON AI CHATBOT")
print("=" * 50)

# Get User Name
name = input("\nEnter your name: ")

print(f"\nWelcome {name}!")
print("I can remember our conversation context.")
print("Type 'exit' to quit.")

# Continuous Chat
while True:

    user_input = input(f"\n{name}: ").strip()

    if user_input.lower() == "exit":
        print("\nThank you for using the chatbot!")
        break

    if not user_input:
        continue

    try:
        # Generate Context-Aware Response
        response = chat.send_message(user_input)

        print("\nAI:")
        print(response.text)

    except Exception as e:
        print("\nAI: Something went wrong.")
        print("Error:", e)