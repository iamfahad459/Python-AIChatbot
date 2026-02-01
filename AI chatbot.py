import random

responses = {
    "hello": ["Hi there!", "Hello! How can I help you today?", "Hey!"],
    "how are you": ["I'm just a computer program, but I'm doing well!", "I'm doing great, thanks for asking!"],
    "what is your name": ["I'm a chatbot created by OpenAI.", "I don't have a name, but you can call me Chatbot."],
    "bye": ["Goodbye! Have a great day!", "See you later!", "Bye! Take care!"],
}

def get_response(user_input):
    
    user_input = user_input.lower()
    
    # Check if the user input matches any key in the responses dictionary
    for key in responses:
        if key in user_input:
            return random.choice(responses[key])
    
    # Default response if no matches are found
    return "I'm not sure how to respond to that. Can you ask something else?"

def chatbot():
    print("Chatbot: Hi! Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ")
        
        if user_input.lower() == 'bye':
            print("Chatbot: Goodbye!")
            break
        
        response = get_response(user_input)
        print(f"Chatbot: {response}")

if __name__ == "__main__":
    chatbot()