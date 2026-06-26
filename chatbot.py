def chatbot_response(user_input):
    # Convert input to lowercase so it catches "Hello", "HELLO", or "hello"
    user_input = user_input.lower()

    # Define rules and responses using if-elif-else statements
    if "hello" in user_input or "hi" in user_input:
        return "Hi there! How can I help you today?"
        
    elif "how are you" in user_input:
        return "I'm doing great, thank you for asking! How are you?"
        
    elif "your name" in user_input:
        return "I am a simple Python rule-based chatbot"
        
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a wonderful day!"
        
    else:
        return "I'm sorry, I don't quite understand that. Could you try phrasing it differently?"

# Main program loop
print("Chatbot: Hello! I am your automated assistant. Type 'bye' to exit.")

while True:
    # Take input from the user
    user_message = input("You: ")
    
    # Send the user message to our function and get the bot's reply
    bot_reply = chatbot_response(user_message)
    
    # Print the bot's reply
    print(f"Chatbot: {bot_reply}")
    
    # If the user said bye, break out of the loop to close the program
    if "bye" in user_message.lower():
        break