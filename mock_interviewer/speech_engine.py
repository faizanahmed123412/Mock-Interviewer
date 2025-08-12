# speech_engine.py
import sys
import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    # You can set properties here if you want, e.g., rate or volume
    engine.say(text)
    engine.runAndWait()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        text_to_speak = sys.argv[1]
        speak(text_to_speak)
    else:
        print("No text provided to speak.")