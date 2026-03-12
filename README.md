# Jarvis Voice Assistant

Jarvis is a **Python-based voice-activated virtual assistant** that listens to user commands and performs tasks such as opening websites, playing music, fetching news, and answering questions using a local AI model.

## Features

* Voice command recognition
* Text-to-speech responses
* Opens popular websites
* Plays music from a custom library
* Fetches latest news using API
* AI-powered responses using a local LLM (Ollama)

## Technologies Used

* Python
* SpeechRecognition
* pyttsx3
* Requests
* Local AI model via Ollama API

## How It Works

1. The program listens for the activation word **"Jarvis"**.
2. Once activated, it listens for a command.
3. It processes predefined commands such as:

   * Open Google
   * Open YouTube
   * Play music
   * Fetch news
4. If the command is unknown, it sends the prompt to a **local AI model** for a response.

## Example Commands

```
Jarvis open Google
Jarvis play song
Jarvis what is artificial intelligence
Jarvis tell me the news
```

## Installation

Install dependencies:

```
pip install -r requirements.txt
```

Run the assistant:

```
python jarvis.py
```

## Author

Agha Ali
