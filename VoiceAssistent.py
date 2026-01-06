import speech_recognition as sr
import pyttsx3
import webbrowser
import wikipedia
import pyjokes
import os
import datetime

# Initialize TTS
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("User:", command)
        return command.lower()
    except:
        speak("Sorry, please repeat.")
        return ""

def wish_user():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning")
    elif hour < 18:
        speak("Good afternoon")
    else:
        speak("Good evening")
    speak("I am your voice assistant. How can I help you?")

def process_command(command):

    # 🕒 Time & Date
    if "time" in command:
        speak(datetime.datetime.now().strftime("The time is %H:%M"))

    elif "date" in command:
        speak(datetime.datetime.now().strftime("Today's date is %d %B %Y"))

    # 🌐 Web & Apps
    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open gmail" in command:
        speak("Opening Gmail")
        webbrowser.open("https://mail.google.com")

    elif "open linkedin" in command:
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")

    # 🔍 NLP-Based Search
    elif any(word in command for word in ["search", "find", "look for"]):
        query = command.replace("search", "").replace("find", "")
        speak(f"Searching for {query}")
        webbrowser.open(f"https://www.google.com/search?q={query}")

    # 📚 Information Retrieval
    elif any(word in command for word in ["what is", "who is", "tell me about"]):
        try:
            result = wikipedia.summary(command, sentences=2)
            speak(result)
        except:
            speak("Information not found")

    # 😂 Fun
    elif "joke" in command:
        speak(pyjokes.get_joke())

    # 💻 System Control
    elif "shutdown" in command:
        speak("Shutting down the system")
        os.system("shutdown /s /t 1")

    elif "restart" in command:
        speak("Restarting the system")
        os.system("shutdown /r /t 1")

    # ❌ Exit
    elif "exit" in command or "stop" in command:
        speak("Goodbye")
        exit()

    else:
        speak("Command not recognized")

# 🔁 Main Loop
wish_user()
while True:
    user_command = listen()
    process_command(user_command)
