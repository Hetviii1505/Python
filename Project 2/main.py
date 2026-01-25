# AI study Buddy - Rule Based Chat assistant 
# This is a simple rule-based chat assistant that responds to user inputs based on predefined rules.

import datetime
import time 

# Greeting Message  
name = input("Hello! What's your name?\n")  
presentHour = int(datetime.datetime.now().hour)

if presentHour < 12:
    print(f"Good morning {name}! Welcome to AI Study Buddy!")
elif presentHour < 18:
    print(f"Good afternoon {name}! Welcome to AI Study Buddy!")
else:
    print(f"Good evening {name}! Welcome to AI Study Buddy!")
    
print("Ask me anything related to AI studies, and I'll do my best to help you.")
print("Type 'bye' to end the chat.")

# Chatbot Messages and Responses
responses = {
    "Hello": "Hey there! How can I assist you with your AI studies today?",
    "How are you?": "I'm just a program, but thanks for asking! How can I help you?",
    "Motivate me": "Believe in yourself! Every expert was once a beginner. Keep pushing forward!",
    "What is python?": "Python is a high-level, interpreted programming language known for its readability and versatility. It's widely used in AI development.",
    "How can I learn AI?": "Start with the basics of programming, then move on to machine learning concepts. Online courses, tutorials, and practice projects can be very helpful.",
    "What are some popular AI libraries?": "Some popular AI libraries include TensorFlow, PyTorch, Keras, and Scikit-learn.",
    "What is machine learning?": "Machine learning is a subset of AI that focuses on building systems that can learn from and make decisions based on data.",
    "Tell me a joke": "Why did the AI go to school? Because it had a lot of learning to do!"
} 

# Chat Loop
while True:
    user_input = input("\nHow can I help you today? ")
    
    if user_input.lower() == 'bye':
        print("AI Study Buddy: Goodbye! Happy studying!")
        break
    
    response_found = False
    for key in responses:
        if key.lower() in user_input.lower():
            print(f"AI Study Buddy: {responses[key]}")
            response_found = True
            break
    
    if not response_found:
        print("AI Study Buddy: I'm sorry, I don't have an answer for that. Can you ask something else?")
    
    time.sleep(1)  # Pause for a moment before the next input


