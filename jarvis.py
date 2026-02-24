import speech_recognition as sr
import pyttsx3
import pywhatkit
import wikipedia
import pyjokes
import datetime
import os
import sys
import requests

def talk(text):
    print(f"Jarvis: {text}")
    try:
        # Re-initializing inside the function forces the audio to reset
        engine = pyttsx3.init('sapi5')
        voices = engine.getProperty('voices')
        # Try voices[0] if voices[1] gives you an error
        engine.setProperty('voice', voices[1].id)
        engine.setProperty('rate', 180)
        
        engine.say(text)
        engine.runAndWait()
        engine.stop() 
    except Exception as e:
        print(f"Audio Error: {e}")

def take_command():
    listener = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("\nListening...")
            listener.adjust_for_ambient_noise(source, duration=0.5)
            voice = listener.listen(source, timeout=5, phrase_time_limit=8)
            command = listener.recognize_google(voice)
            command = command.lower()
            
            if 'jarvis' in command:
                command = command.replace('jarvis', '').strip()
            
            print(f"You: {command}")
            return command
            
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        print("Jarvis: Speech service is currently unavailable.")
        return ""
    except Exception:
        return ""

def ask_ai(prompt):
    try:
        url = "http://localhost:11434/api/generate"
        payload = {
            "model": "llama3",
            "prompt": f"You are Jarvis, a smart AI assistant. Keep it brief.\nUser: {prompt}\nJarvis:",
            "stream": False
        }
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            result = response.json()
            answer = result.get('response', "").strip()
            return answer
        else:
            return "I'm having trouble connecting to my local brain."
    except Exception:
        return "My intelligence core is offline. Please ensure Ollama is running."

def run_jarvis():
    command = take_command()
    
    if not command or command.strip() == "":
        return

    if "shutdown" in command or "exit" in command:
        talk("Goodbye Prasanna. Powering down.")
        sys.exit()

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        talk(f"The current time is {current_time}")

    elif "date" in command:
        today = datetime.date.today().strftime("%B %d, %Y")
        talk(f"Today's date is {today}")

    elif "play" in command:
        song = command.replace("play", "").strip()
        talk(f"Playing {song} on YouTube")
        pywhatkit.playonyt(song)

    elif "who is" in command or "what is" in command:
        person = command.replace("who is", "").replace("what is", "").strip()
        try:
            info = wikipedia.summary(person, sentences=2)
            talk(info)
        except Exception:
            talk("I couldn't find a specific Wikipedia entry for that.")

    elif "open chrome" in command:
        talk("Opening Chrome")
        os.system("start chrome")

    elif "open code" in command or "open vs code" in command:
        talk("Opening Visual Studio Code")
        os.system("code")

    elif "joke" in command:
        talk(pyjokes.get_joke())

    else:
        ai_response = ask_ai(command)
        talk(ai_response)

if __name__ == "__main__":
    # Start the engine once to announce initialization
    talk("Initializing Jarvis. Systems are now online.")
    while True:
        try:
            run_jarvis()
        except KeyboardInterrupt:
            talk("Manual shutdown initiated.")
            sys.exit()