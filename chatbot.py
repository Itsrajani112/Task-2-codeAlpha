def chatbot():
    print("=" * 50)
    print("        WELCOME TO BASIC CHATBOT")
    print("=" * 50)
    print("Type 'help' to see available commands.")
    print("Type 'bye' to exit the chatbot.")

    while True:
        user_input = input("\nYou: ").lower()

        if user_input == "hello":
            print("Bot: Hi! How can I help you today?")

        elif user_input == "hi":
            print("Bot: Hello! Nice to meet you.")

        elif user_input == "how are you":
            print("Bot: I am fine, thank you!")

        elif user_input == "what is your name":
            print("Bot: My name is Basic ChatBot.")

        elif user_input == "who created you":
            print("Bot: I was created using Python programming.")

        elif user_input =
