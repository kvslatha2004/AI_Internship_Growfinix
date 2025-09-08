
from gtts import gTTS
import playsound
import datetime
import os
import webbrowser

# Speak function using gTTS
def speak(text):
    print(f"Assistant: {text}")  # also show text in console
    tts = gTTS(text)
    tts.save("voice.mp3")
    playsound.playsound("voice.mp3")
    os.remove("voice.mp3")  # delete after playing to avoid clutter

# Greet the user based on current time
def greet_user():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning!")
    elif hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")

    speak("I am your assistant. How can I help you?")

# Execute commands
def execute_command(command):
    command = command.lower()

    if "time" in command:
        time_str = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {time_str}")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "play music" in command:
        music_path = "C:\\Users\\kvsla_7st47qf\\Music\\song.mp3"\
""  # CHANGE this path
        if os.path.exists(music_path):
            speak("Playing your music")
            playsound.playsound(music_path)
        else:
            speak("Music file not found. Please check the path.")

    elif "exit" in command or "quit" in command:
        speak("Goodbye! Have a nice day.")
        exit()

    else:
        speak("Sorry, I didn't understand that command.")

# Main function
if __name__ == "__main__":
    greet_user()
    while True:
        command = input("Enter your command: ")
        execute_command(command)
