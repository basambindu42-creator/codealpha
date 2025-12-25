def chatbot_response(user_input):
    """
    This function returns a predefined response
    based on the user's input.
    """
    user_input = user_input.lower()

    if user_input == "hello":
        return "Hi!"

    elif user_input == "how are you":
        return "I'm fine, thanks!"

    elif user_input == "bye":
        return "Goodbye!"

    else:
        return "Sorry, I don't understand."


print("----- Simple Rule-Based Chatbot -----")
print("Type 'bye' to end the conversation.\n")

while True:
    user_input = input("You: ")
    response = chatbot_response(user_input)
    print("Bot:", response)

    if user_input.lower() == "bye":
        break

print("\nChat ended.")
