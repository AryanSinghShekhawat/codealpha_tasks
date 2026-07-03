def get_bot_response(user_input):
    """
    Function containing the rule-based logic for predefined responses.
    Converts input to lowercase to ensure matching is case-insensitive.
    """
    # Clean user input
    user_input = user_input.lower().strip()

    # Predefined rule-based responses
    if "hello" in user_input or "hi" in user_input:
        return "🤖 Bot: Hi! How can I help you today?"
        
    elif "how are you" in user_input:
        return "🤖 Bot: I'm fine, thanks! How are you doing?"
        
    elif "your name" in user_input:
        return "🤖 Bot: I am a simple rule-based Python chatbot."
        
    elif "bye" in user_input or "exit" in user_input:
        return "🤖 Bot: Goodbye! Have a great day!"
        
    else:
        # Fallback response if the input doesn't match any rules
        return "🤖 Bot: I'm sorry, I don't understand that. Could you try saying 'hello', 'how are you', or 'bye'?"


def start_chatbot():
    """
    Main loop to keep the conversation going using input/output.
    """
    print("==============================================")
    print("🤖 Chatbot Initialized. Type 'bye' to exit. 🤖")
    print("==============================================")

    while True:
        # Get input from the user
        user_message = input("\nYou: ")
        
        # Guard clause for empty inputs
        if not user_message.strip():
            continue
            
        # Get the bot's response using our rule function
        response = get_bot_response(user_message)
        print(response)
        
        # Break the loop and terminate if the user says goodbye
        if "bye" in user_message.lower() or "exit" in user_message.lower():
            break


if __name__ == "__main__":
    start_chatbot()