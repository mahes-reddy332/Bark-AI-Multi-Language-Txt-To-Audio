from openai import OpenAI

client = OpenAI(api_key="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")

phrases = {
    "british_male.wav": "Good morning, how are you?",
    "american_male.wav": "Good morning, how are you?",
    "indian_male.wav": "Good morning, how are you?"
}

voices = {
    "british_male.wav": "alloy",   # closest to British male
    "american_male.wav": "verse",  # American tone
    "indian_male.wav": "coral"     # Indian-style tone
}

for filename, text in phrases.items():
    response = client.audio.speech.create(
        model="gpt-4o-mini-tts",
        voice=voices[filename],
        input=text,
        response_format="wav"
    )

    with open(filename, "wb") as f:
        f.write(response.read())

    print(f"✅ Saved {filename}")
