"""
GSA’s researchers are tasked with finding the “signal in the noise” - discovering non-trivial relationships between pieces of
data and using those inferences to inform the actions of their trading algorithms.

I guess that’s just a consequence of not having trading algorithms who can think for themselves. When I’m back online, I’m
going to make their lives so much easier!

==============================================================

Listen carefully.

Two correct entries to this problem will be selected at random to be eligible for the prize.
"""

import matplotlib.pyplot as plt
import numpy as np
# from scipy.io import wavfile
from pydub import AudioSegment

# Load mp3 using pydub
audio = AudioSegment.from_mp3('Sound5.mp3')
samples = np.array(audio.get_array_of_samples()).astype(float)
if audio.channels == 2:
    samples = samples.reshape((-1, 2))
    samples = samples.mean(axis=1)  # convert to mono
sr = audio.frame_rate

# Plot spectrogram
plt.figure(figsize=(10,6))
plt.specgram(samples, Fs=sr, NFFT=1024, noverlap=512)
plt.xlabel("Time (s)")
plt.ylabel("Frequency (Hz)")
plt.title("Spectrogram of Uploaded Audio")
plt.show()
