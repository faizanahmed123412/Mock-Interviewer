AI Voice-to-Voice Mock Interview (Command-Line)
This project provides a real-time, interactive, voice-to-voice mock interview experience directly from your command line. It utilizes Google's Gemini AI to conduct the interview, listening to your spoken responses and replying verbally. Beyond just conversation, it offers insightful sentiment and confidence analysis of your answers, culminating in a comprehensive interview report.

✨ Features
Real-time Speech Interaction: Engage in a live, spoken interview where the AI asks questions and you provide verbal answers via your microphone.

Intelligent AI Interviewer: Powered by the Gemini 1.5 Flash model, the AI acts as a professional interviewer for a Python Developer role, providing relevant questions and constructive feedback.

Speech-to-Text (STT): Transcribes your spoken answers into text using the speech_recognition library.

Text-to-Speech (TTS): Converts the AI's textual responses into natural-sounding speech using pyttsx3 (run in a separate process to avoid blocking).

Sentiment & Confidence Analysis: Analyzes the sentiment (Positive, Negative, Neutral) and a derived confidence score of your transcribed spoken responses.

Detailed Interview Report: Generates a summary report at the end of the interview, including a transcript of the conversation and an analysis of each answer's sentiment and confidence.

Robust Audio Handling: Implements error handling for microphone timeouts, ensuring a smoother user experience.

🛠️ Technologies Used
Python 3.x: The core programming language.

Google Gemini AI: For the intelligent conversational capabilities.

speech_recognition: For capturing audio from the microphone and converting it to text.

pyttsx3: For local, offline text-to-speech synthesis.

subprocess & shlex: For running the TTS engine in a separate process, preventing the main application from blocking.

nltk (Natural Language Toolkit) & VADER: For performing sentiment analysis on transcribed text.

🚀 Getting Started
Prerequisites
Python 3.11+

A Google Gemini API Key

A working microphone on your system.

1. Installation
First, ensure you have all the required Python libraries installed by running the following command in your terminal:



pip install google-generativeai speech_recognition pyttsx3 nltk

Next, the nltk library requires a specific data package for sentiment analysis. Open a Python terminal and run these commands to download the necessary data:



python -c "import nltk; nltk.download('vader_lexicon')"

2. API Key Configuration
You must set your Gemini API key as an environment variable to securely connect to the model.

On Windows:

DOS

setx GEMINI_API_KEY "YOUR_API_KEY"
On macOS / Linux:


export GEMINI_API_KEY="YOUR_API_KEY"
(Note: For permanent changes, add the export line to your ~/.bashrc or ~/.zshrc file, and then restart your terminal or run source ~/.bashrc.)

3. Project Structure
Ensure your project directory contains the following two Python files:

.
├── mock_interviewer.py
└── speech_engine.py
mock_interviewer.py: The main script that manages the interview logic, AI interaction, and analysis.

speech_engine.py: A helper script used by mock_interviewer.py to handle text-to-speech in a separate process.

🏁 Usage
To start the voice-to-voice mock interview, simply run the main script from your terminal:


python mock_interviewer.py

The AI will verbally introduce itself and ask questions through your computer's speakers. When it's your turn to speak, you will see a "Listening..." prompt. Speak clearly into your microphone. The interview will continue until you verbally say a command like "quit," "exit," "end," or "stop."

At the end of the interview, a detailed report will be printed to your terminal, summarizing your answers and their analysis.

🔮 Future Improvements
Advanced Voice Features: Explore real-time voice emotion recognition from raw audio (beyond just sentiment of transcribed text) for a deeper analysis.

Customizable Roles: Allow users to specify the interview role or topic.

More Sophisticated Feedback: Integrate more nuanced AI feedback based on performance indicators.

Persistent Chat History: Implement saving and loading of interview sessions.

Alternative STT/TTS Engines: Explore other speech-to-text (e.g., Vosk for offline) and text-to-speech (e.g., ElevenLabs API for more natural voices) options.