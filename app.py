import streamlit as st
from bark import generate_audio
from scipy.io.wavfile import write
import numpy as np
import tempfile
from playsound import playsound
import os
import speech_recognition as sr  # optional for pronunciation practice

st.set_page_config(page_title="Language Learning Tool", layout="wide")
st.title("Language Learning Tool with Bark TTS 🎤")

# --- Accent / Voice Selection ---
accent_files = {
    "Default": None,
    "British": "accents/British.wav",
    "American": "accents/American.wav",
    "Indian": "accents/Indian.wav"
}

selected_accent = st.selectbox("Select Accent / Voice Style", list(accent_files.keys()))

# --- Text Input ---
text_input = st.text_area("Enter text to generate audio", height=150)

# --- Generate Audio Button ---
if st.button("Generate Audio"):
    if text_input.strip() == "":
        st.warning("Please enter some text!")
    else:
        st.info("Generating audio, please wait...")

        # Split text into sentences for memory efficiency
        sentences = [s.strip() for s in text_input.split(".") if s.strip()]

        combined_audio_files = []

        for i, sentence in enumerate(sentences):
            # Generate audio with optional accent prompt
            # Generate audio
            audio_array = generate_audio(
                sentence,
                history_prompt=accent_files[selected_accent]
            )

            # Save audio using scipy
            tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
            audio_int16 = np.int16(audio_array * 32767)
            write(tmp_file.name, 24000, audio_int16)
            combined_audio_files.append(tmp_file.name)


        st.success("Audio generated! 🎧")

        # --- Playback ---
        st.write("Click play to listen:")
        for audio_path in combined_audio_files:
            st.write(f"Playing: {audio_path}")
            playsound(audio_path)

        st.write("Listen carefully and repeat for practice! 🎤")

# --- Optional Pronunciation Feedback ---
st.subheader("Pronunciation Practice (Optional)")
st.write("Record yourself speaking and get feedback:")

if st.button("Record and Evaluate"):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("Recording... Speak now!")
        audio = r.listen(source, timeout=5, phrase_time_limit=10)
        st.info("Processing your speech...")
        try:
            user_text = r.recognize_google(audio)
            st.success(f"You said: {user_text}")
            # Simple comparison with original text
            accuracy = len(set(user_text.lower().split()) & set(text_input.lower().split())) / len(text_input.split()) * 100
            st.write(f"Pronunciation accuracy: {accuracy:.2f}%")
        except Exception as e:
            st.error(f"Could not process your speech: {e}")
