print("🤖 Hello! I am your chatbot.")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    # Greetings
    if "hello" in user or "hi" in user:
        print("Bot: Hello! How can I help you? 😊")

    # Asking about bot
    elif "your name" in user:
        print("Bot: I am CodSoft AI Bot 🤖")

    elif "how are you" in user:
        print("Bot: I'm doing great! Thanks for asking 😄")

    # Help
    elif "help" in user:
        print("Bot: I can chat with you! Try saying hello, ask my name, or say bye.")

    # Time (extra feature ⭐)
    elif "time" in user:
        import datetime
        print("Bot: Current time is", datetime.datetime.now().strftime("%H:%M"))

    # Exit
    elif "bye" in user:
        print("Bot: Goodbye! Have a nice day 👋")
        break

    # Default response
    else:
        print("Bot: Sorry, I didn't understand that 😅")