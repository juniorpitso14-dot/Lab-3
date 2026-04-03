import os
from openai import OpenAI

# Get API key from environment
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise EnvironmentError("Set OPENAI_API_KEY environment variable before running the app.")

# Initialize OpenAI client (v1.0.0+ API)
client = OpenAI(api_key=OPENAI_API_KEY)


def get_llm_response(user_input: str) -> str:
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": user_input}
            ],
            max_tokens=100,
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    print("Modern AI Chatbot (using OpenAI)")
    print("Type 'quit' to stop.\n")

    while True:
        user = input("You: ")

        if user.lower() == "quit":
            print("Bot: Goodbye!")
            break

        print("Bot:", get_llm_response(user))

    while True:
        user = input("You: ")

        if user.lower() == "quit":
            print("Bot: Goodbye!")
            break

        print("Bot:", get_llm_response(user))