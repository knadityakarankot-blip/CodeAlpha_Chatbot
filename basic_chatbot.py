# ==========================================
# Task 4: Basic Chatbot
# Author: KN Aditya
# ==========================================

def chatbot():
    print("===================================")
    print(" Welcome to the Basic Chatbot 🤖")
    print(" Type 'bye' to exit.")
    print("===================================")

    while True:
        user = input("\nYou: ").lower().strip()

        if user == "hello":
            print("Bot: Hi!")

        elif user == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user == "what is your name":
            print("Bot: I am a Basic Chatbot.")

        elif user == "who created you":
            print("Bot: I was created by KN Aditya.")

        elif user == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

# Run the chatbot
chatbot()
