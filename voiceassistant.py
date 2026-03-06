import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime

# Initialize speech engine
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)

        try:
            audio = r.listen(source)
            command = r.recognize_google(audio)
            command = command.lower()

            print("You said:", command)
            return command

        except sr.UnknownValueError:
            speak("Sorry, I did not understand.")
            return ""

        except sr.RequestError:
            speak("Speech service is unavailable.")
            return ""


def execute_command(command):

    if "hello" in command:
        speak("Hello! How can I help you?")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M:%S")
        speak("Current time is " + time)

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

    elif "search" in command:
        query = command.replace("search", "")
        url = "https://www.google.com/search?q=" + query
        webbrowser.open(url)
        speak("Searching for " + query)

    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        return False

    else:
        speak("Command not recognized.")

    return True


speak("Personal Voice Assistant started")

running = True

while running:
    command = listen()

    if command:
        running = execute_command(command)