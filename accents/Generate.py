from bark import SAMPLE_RATE, generate_audio, preload_models
import scipy.io.wavfile as wavfile

# 🔹 Load Bark models (only the first time takes a few minutes)
preload_models()

# 🔹 Phrase
text = "Good morning, how are you?"

# 🔹 Accent configurations
accents = {
    "british_male.wav": "v2/en_speaker_6",  # slightly British tone
    "american_male.wav": "v2/en_speaker_9", # typical American male
    "indian_male.wav": "v2/en_speaker_1"    # Indian-accented voice
}

# 🔹 Generate and save
for filename, voice_preset in accents.items():
    print(f"🎙️ Generating {filename} ...")
    audio_array = generate_audio(text, history_prompt=voice_preset)
    wavfile.write(filename, SAMPLE_RATE, audio_array)
    print(f"✅ Saved {filename}")

print("\nAll accent files generated successfully!")
