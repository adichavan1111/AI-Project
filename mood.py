import streamlit as st
from textblob import TextBlob
import os
import pyttsx3
from gtts import gTTS

engine = pyttsx3.init()
st.title("😊 Mood Detector from Text")

user_input = st.text_input("Enter your message:")

if st.button("Detect Mood"):
    if user_input.strip() != "":
        polarity = TextBlob(user_input).sentiment.polarity

        if polarity > 0.2:
            mood = "happy"
            st.success(f"Mood Detected: **{mood.upper()}**")
            st.image("happy.png", width=200, caption=None, output_format="auto")

        elif polarity < -0.1:
            mood = "sad"
            st.error(f"Mood Detected: **{mood.upper()}**")
            st.image("sad.png", width=200)

        else:
            mood = "neutral"
            st.info(f"Mood Detected: **{mood.upper()}**")
            st.image("Netual.png", width=200)

        # --- Convert text to speech ---
        tts = gTTS(text=f"The detected mood is {mood}", lang='en')
        audio_file = "mood.mp3"
        tts.save(audio_file)

        # --- Play audio in browser ---
        audio_bytes = open(audio_file, 'rb').read()
        st.audio(audio_bytes, format='audio/mp3')    

    else:
        st.warning("Please enter some text.")

