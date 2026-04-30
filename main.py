from dotenv import load_dotenv
import os
import anthropic

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

print("Chat with Claude! Type quit to exit")
print("-" * 40)

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        print("Goodbye!")
        break

    if user_input.strip() == "":
        print("Please type something first!")
        continue


    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        messages=[
           {"role": "user", "content": user_input}
    ]
    )


# print(message.content[0].text)
    print(f"Claude: {message.content[0].text}")
    print("-" * 40)

# from dotenv import load_dotenv — brings in the tool that reads your .env file
# import os — lets Python access your system environment variables
# import anthropic — brings in the Anthropic library we installed
# load_dotenv() — actually reads your .env file and loads your key
# client = anthropic.Anthropic(...) — creates your connection to Claude using your key
# message = client.messages.create(...) — sends a message to Claude
# model= — which Claude model to use. Haiku is fast and cheap, perfect for learning
# messages=[...] — the actual conversation. Role is user, content is what you're saying
# print(message.content[0].text) — prints Claude's reply to your terminal