import random
import nltk
import requests
from nltk.tokenize import word_tokenize

nltk.download('punkt')

intents = {
    "greeting": {
        "patterns": ["hi", "hello", "hey"],
        "responses": ["Hello! How can I help you?"]
    },
    "support": {
        "patterns": ["help", "issue", "problem"],
        "responses": ["Please describe your issue."]
    },
    "order": {
        "patterns": ["order", "order status"],
        "responses": ["Please provide your order ID."]
    },
    "weather": {
        "patterns": ["weather", "temperature"],
        "responses": []
    },
    "bye": {
        "patterns": ["bye", "thank you"],
        "responses": ["Thank you! Have a nice day."]
    }
}

def get_weather(city="Bangalore"):
    try:
        url = f"https://wttr.in/{city}?format=3"
        response = requests.get(url, timeout=5)
        return response.text
    except:
        return "Unable to fetch weather right now."

def get_response(text):
    text = text.lower()
    words = word_tokenize(text)

    for intent, data in intents.items():
        for pattern in data["patterns"]:
            if pattern in text:
                if intent == "weather":
                    return get_weather()
                return random.choice(data["responses"])

    return "Sorry, I didn't understand. Please try again."

print("🤖 AI Chatbot Started (type 'exit' to quit)")

while True:
    user = input("You: ")
    if user.lower() == "exit":
        print("Bot: Goodbye!")
        break
    print("Bot:", get_response(user))
