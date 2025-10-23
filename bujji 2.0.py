import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyautogui

voice = pyttsx3.init()


def talk(text):
    voice.say(text)
    voice.runAndWait()


def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio)
            command = command.lower()
            print(f"Command received: {command}")
        except sr.UnknownValueError:
            print("Please repeat the command.")
            return ""
    return command


def wishme():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        talk("good morning sir!")
    elif hour >= 12 and hour < 15:
        talk("good afternoon sir!")
    else:
        talk("good evening sir!")
    talk("how can i help you")


wishme()


def run_solo():
    command = take_command()
    if not command:
        return

    if "play" in command:
        song = command.replace('play', '').strip()
        talk(f"Playing {song}")
        pywhatkit.playonyt(song)

    elif "time" in command:
        time = datetime.datetime.now().strftime('%H:%M')
        print(time)
        talk(f"The current time is {time}")

    elif "date" in command:
        date = datetime.datetime.now().strftime("%A, %B %d, %Y")
        print(date)
        talk(f"Today's date is {date}")

    elif "search" in command:
        person = command.replace('search', '').strip()
        talk("Searching for information...")
        info = wikipedia.summary(person, sentences=3)
        print(info)
        talk(info)

    elif "your name" in command:
        talk("Hi, my name is Solo. I am your voice assistant")

    elif "open firefox" in command:
        pyautogui.moveTo(1174, 1052)
        pyautogui.click()

    elif "open file manager" in command:
        pyautogui.moveTo(1021, 1051)
        pyautogui.click()

    elif "exit" in command:
        pyautogui.moveTo(1891, 12)
        pyautogui.click()


while True:
    run_solo()

