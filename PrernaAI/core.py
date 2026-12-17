# Main class of the PrernaAI chatbot
class PrernaAI:
# Initialize the chatbot
    def __init__(self):
        print("Welcome to PrernaAI!")
# Recive and process user message
    def chat(self):
# Get a message from the user
        message = input("Enter message: ").strip().lower()
# Check wheter user says 
        if message == "Hello!":
            print("PrernaAI: Hello! how can i help you today?")
# Check the Nigitive Answers
        else:
            print("PrernaAI: I dont undestand.")