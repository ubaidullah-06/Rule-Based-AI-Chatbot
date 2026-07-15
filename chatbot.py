
responses = {
    "hello": "Hi! How can I help you?",
    "hi": "Hello! Nice to meet you.",
    "how are you": "I am doing great. Thanks for asking!",
    "what is ai": "AI stands for Artificial Intelligence.",
    "who are you": "I am a rule-based AI chatbot.",
    "what can you do": "I can answer some predefined questions.",
    "help": "You can greet me or ask me basic questions about AI."
}

print("AI Chatbot: Hello! Type 'exit' to close the chatbot.")

while True:
    user_input = input("You: ").lower().strip()

    if user_input in ["exit", "quit", "bye"]:
        print("AI Chatbot: Goodbye! Have a great day.")
        break

    reply = responses.get(
        user_input,
        "Sorry, I do not understand that question."
    )

    print("AI Chatbot:", reply)