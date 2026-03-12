import speech_recognition as sr
import pyttsx3
import webbrowser
import requests
import musiclibrary

# initialization
recognizer = sr.Recognizer()  # for voice recoginition
engine = pyttsx3.init("sapi5")  # text to speech engine
newsapi = "e80b6e5537df4c29b4a270ee4f7e7302"  # api for fetching news


# speak function
def speak(text):
    """Text ko voice me bolne ka function | Text to speech"""
    engine.say(text)
    engine.runAndWait()


# ai chat function
def askAI(prompt):
    """Local AI model se jawab lena | Ask local AI (Ollama)"""
    try:
        # short response for speed
        prompt = f"You are Jarvis, a helpful assistant. Answer briefly in 2 sentences: {prompt}"

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "phi3", "prompt": prompt, "stream": False},
        )

        answer = response.json()["response"]
        engine.say(answer)
        engine.runAndWait()
        print(answer)

    except Exception as e:
        engine.say("Sorry, I could not get an answer.")
        engine.runAndWait()
        print("AI Error:", e)


# process user commands
def processCommand(command):
    """
    User ka command process karna | Process user voice commands
    Predefined commands pehle check hote hain
    Agar unknown hai, AI se pooch lo
    """
    command = command.lower()
    print("Command received:", command)

    # predefined commands
    if "open google" in command:
        engine.say("Opening Google")
        engine.runAndWait()
        webbrowser.open("https://google.com")

    elif "open facebook" in command:
        engine.say("Opening Facebook")
        engine.runAndWait()
        webbrowser.open("https://facebook.com")

    elif "open youtube" in command:
        engine.say("Opening YouTube")
        engine.runAndWait()
        webbrowser.open("https://www.youtube.com")

    elif "open linkedin" in command:
        engine.say("Opening Linkedin")
        engine.runAndWait()
        webbrowser.open("https://www.linkedin.com")

    elif command.startswith("play"):
        # play music from library/library se gana bajao
        song = command.split(" ")[1]
        link = musiclibrary.music.get(song)
        if link:
            engine.say(f"Playing {song}")
            engine.runAndWait()
            webbrowser.open(link)
        else:
            engine.say("Song not found")
            engine.runAndWait()

    elif "news" in command:
        # fetch top news headlines top 20 news
        engine.say("Fetching news")
        engine.runAndWait()
        r = requests.get(
            f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}"
        )
        if r.status_code == 200:
            articles = r.json().get("articles", [])[:20]
            headlines = ". ".join([a["title"] for a in articles])
            engine.say(headlines)
        else:
            engine.say("Sorry, could not fetch news")
            engine.runAndWait()

    # else using ai for any command
    else:
        askAI(command)


# main loop
if __name__ == "__main__":
    engine.say("Initializing Jarvis...")
    engine.runAndWait()
    while True:
        try:
            # listen for activation word 'Jarvis'
            with sr.Microphone() as source:
                print("Listening for 'Jarvis'...")
                recognizer.adjust_for_ambient_noise(source, duration=0.1)
                recognizer.pause_threshold = 1.5
                audio = recognizer.listen(source)
                word = recognizer.recognize_google(
                    audio, language="en-US", show_all=False
                )

            if "jarvis" in word.lower():
                engine.say("At your service, Sir")
                print("Jarvis Activated...")

                # listen for the actual command
                with sr.Microphone() as source:
                    audio = recognizer.listen(source)
                    command = recognizer.recognize_google(audio)
                    processCommand(command)

        except Exception as e:
            print("Error:", e)
