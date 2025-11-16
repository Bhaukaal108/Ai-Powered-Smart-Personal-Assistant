import datetime
import time
import webbrowser
import requests
import nltk
from nltk.tokenize import word_tokenize

# Download tokenizer if first time
nltk.download('punkt')

# Text-to-screen response
def speak(text):
    print("Assistant:", text)


# ------------------------
# DATE & TIME MODULE
# ------------------------

def tell_time():
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    speak(f"The current time is {current_time}")

def tell_date():
    today = datetime.date.today()
    speak(f"Today's date is {today.strftime('%B %d, %Y')}")


# ------------------------
# WEATHER MODULE
# ------------------------

def get_weather(city):
    api_key = "YOUR_OPENWEATHERMAP_API_KEY"   # Replace with API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] == 200:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            speak(f"Weather in {city}: {temp}°C, {desc}")
        else:
            speak("City not found.")
    except:
        speak("Unable to fetch weather. Please check your internet.")


# ------------------------
# REMINDER MODULE
# ------------------------

def set_reminder(task, seconds):
    speak(f"Reminder set for: {task} (in {seconds} seconds)")
    time.sleep(seconds)
    speak(f"Reminder alert! Don't forget to {task}")


# ------------------------
# SEARCH MODULE
# ------------------------

def google_search(query):
    speak(f"Searching for: {query}")
    webbrowser.open(f"https://www.google.com/search?q={query}")


# ------------------------
# WEBSITE OPENING MODULE
# ------------------------

def open_website(site):
    speak(f"Opening {site}")
    webbrowser.open(f"https://{site}.com")


# ------------------------
# NLP INTENT IDENTIFICATION
# ------------------------

def identify_intent(command):
    tokens = word_tokenize(command)

    intents = {
        "time": ["time"],
        "date": ["date", "day"],
        "weather": ["weather", "temperature"],
        "reminder": ["remind", "reminder"],
        "open": ["open", "website", "launch"],
        "search": ["search", "google", "find"]
    }

    for intent, keywords in intents.items():
        if any(word in tokens for word in keywords):
            return intent

    return "unknown"


# ------------------------
# MAIN ASSISTANT LOOP
# ------------------------

def ai_assistant():
    speak("Hello! I am your AI Smart Personal Assistant.")
    speak("Type your commands below:")

    while True:
        command = input("\nYou: ").lower()

        if command in ["bye", "exit", "stop"]:
            speak("Goodbye!")
            break

        intent = identify_intent(command)

        # Time
        if intent == "time":
            tell_time()

        # Date
        elif intent == "date":
            tell_date()

        # Weather
        elif intent == "weather":
            city = input("Enter city: ")
            get_weather(city)

        # Set reminder
        elif intent == "reminder":
            task = input("What should I remind you about? ")
            seconds = int(input("After how many seconds? "))
            set_reminder(task, seconds)

        # Open Website
        elif intent == "open":
            site = input("Enter website name (e.g., youtube): ")
            open_website(site)

        # Google Search
        elif intent == "search":
            query = input("What do you want to search? ")
            google_search(query)

        else:
            speak("Sorry, I did not understand. Can you rephrase?")


# RUN
ai_assistant()
