
def chatbot():
    print("===== BASIC CHATBOT =====")
    print("Bot: Hello! Welcome to my chatbot.")
    print("Bot: You can type hello, how are you, or bye.")

    while True:
        user = input("\nYou: ").lower()

        if user == "hello":
            print("Bot: Hi!")

        elif user == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I don't understand.")

chatbot()
