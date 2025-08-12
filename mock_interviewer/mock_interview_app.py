# mock_interviewer.py
import google.generativeai as genai
import os
import speech_recognition as sr
import subprocess
import shlex
import nltk
import time
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# 1. API and Library Configuration
try:
     genai.configure(api_key="YOUR_ACTUAL_GEMINI_API_KEY")

except Exception as e:
    print(f"Error configuring Gemini API: {e}")
    print("Please make sure you have set the GEMINI_API_KEY environment variable.")
    exit()

# Download the VADER lexicon for sentiment analysis
try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except nltk.downloader.DownloadError:
    print("Downloading VADER lexicon for sentiment analysis...")
    nltk.download('vader_lexicon')

# Initialize the sentiment analyzer
analyzer = SentimentIntensityAnalyzer()
r = sr.Recognizer()

# Define the system prompt for the interview
SYSTEM_PROMPT = """You are a professional and friendly AI interviewer.
Your task is to conduct a mock job interview for the role of a Python Developer.
Start by introducing yourself and asking the first question.
Keep your questions concise and focused on the user's responses.
After the user's answer, provide constructive but brief feedback and then ask a follow-up question or move to the next topic.
After a few questions, conclude the interview and thank the user for their time.
"""

# Initialize the Gemini model with the system prompt
model = genai.GenerativeModel('gemini-1.5-flash', system_instruction=SYSTEM_PROMPT)
chat = model.start_chat(history=[])

# 2. Voice-to-Text and Text-to-Voice Functions
def speak_text(text):
    """Speaks text using a separate subprocess to prevent blocking."""
    print(f"Interviewer: {text}")
    try:
        # Pass the text to the speech_engine.py script
        process = subprocess.Popen(['python', 'speech_engine.py', shlex.quote(text)])
        process.wait()
    except FileNotFoundError:
        print("Error: 'speech_engine.py' not found. Ensure it's in the same directory.")
        
def listen_for_voice():
    """Listens for user's voice input and converts to text."""
    try:
        with sr.Microphone() as source:
            print("Listening...")
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source, timeout=7, phrase_time_limit=10) 
            
        print("Recognizing...")
        user_input = r.recognize_google(audio)
        print(f"You: {user_input}")
        return user_input
        
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
        return ""
    except sr.WaitTimeoutError:
        print("Listening timed out. I didn't hear you. Please try again.")
        return ""
    except sr.RequestError as e:
        print(f"Could not request results from Google Speech Recognition service; {e}")
        return ""

# 3. Sentiment and Confidence Analysis
def analyze_sentiment_and_confidence(text):
    """
    Analyzes the sentiment of a given text and returns a dictionary with scores.
    """
    if not text:
        return {'sentiment': 'Neutral', 'compound_score': 0, 'confidence_score': 0}

    vs = analyzer.polarity_scores(text)
    compound_score = vs['compound']

    sentiment = 'Neutral'
    if compound_score >= 0.05:
        sentiment = 'Positive'
    elif compound_score <= -0.05:
        sentiment = 'Negative'
    
    confidence_score = abs(compound_score) * 100

    return {
        'sentiment': sentiment,
        'compound_score': compound_score,
        'confidence_score': confidence_score
    }

# 4. Main Interview Loop
def start_voice_interview():
    """Main function to run the voice interview."""
    speak_text("Welcome to the mock interview. Let's begin!")
    
    response = chat.send_message("Please start the interview.")
    speak_text(response.text)
    
    interview_log = []

    while True:
        user_response = listen_for_voice()
        
        if user_response.lower() in ["quit", "exit", "end", "stop"] or user_response == "":
            speak_text("Thank you for your time. The interview is now complete. Generating final report.")
            break

        analysis = analyze_sentiment_and_confidence(user_response)
        
        # Log the question, answer, and analysis
        interview_log.append({
            'question': chat.history[-1].parts[0].text,
            'answer': user_response,
            'analysis': analysis
        })
        
        print(f"Sentiment: {analysis['sentiment']} (Compound: {analysis['compound_score']:.2f}) | Confidence Score: {analysis['confidence_score']:.2f}/100")
        
        ai_response = chat.send_message(user_response)
        speak_text(ai_response.text)

    # 5. Final Report
    print("\n--- Interview Report ---")
    total_confidence = 0
    if interview_log:
        for i, entry in enumerate(interview_log):
            print(f"\nQuestion {i+1}: {entry['question']}")
            print(f"Your Answer: {entry['answer']}")
            print(f"Analysis: Sentiment = {entry['analysis']['sentiment']} | Confidence = {entry['analysis']['confidence_score']:.2f}/100")
            total_confidence += entry['analysis']['confidence_score']
        
        avg_confidence = total_confidence / len(interview_log)
        print(f"\n--- Overall Interview Score ---")
        print(f"Average Confidence Score: {avg_confidence:.2f}/100")
    else:
        print("No questions were answered.")
    print("------------------------")

if __name__ == "__main__":
    start_voice_interview()