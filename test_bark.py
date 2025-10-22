from bark import generate_audio
import numpy as np
from scipy.io.wavfile import write

text = "Hello, this is a test of Bark TTS."

audio_array = generate_audio(text)

write("test.wav", 24000, np.int16(audio_array * 32767))

print("Audio generated and saved as test.wav")
