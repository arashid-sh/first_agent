import time
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

if not client:
    print("Error: OPENAI_API_KEY is not set")
    exit()


def chat_with_ai():
    print("\n🤖 AI Chatbot: Type 'exit' to end the chat. \n")

    while True:
        user_input = input("🟢 You: ").strip()

        if not user_input:
            print ("⚠️ AI: Please enter a message.")
            continue
        if user_input.lower() == "exit":
            print("AI Chatbot: Goodbye!")
            break

        response = get_ai_response(user_input)

        if "❌ Error" in response:
            print(response)  # Handle API errors
            print("🔄 Retrying in 5 seconds...\n")
            time.sleep(5)
            continue

        print(response)


def get_ai_response(user_input):
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": user_input}]
            )
        ai_message = response.choices[0].message.content.strip()
        return f"🧠 AI: {ai_message}"  # Adds emoji for clarity
    except Exception as e:
        return f"❌ Error: {str(e)}"

#Run the chatbot
chat_with_ai()
