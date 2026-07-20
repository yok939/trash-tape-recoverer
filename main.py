import matplotlib.pyplot as plt
import numpy as np
from scipy.io import wavfile

import pathlib

import sounddevice


samplerate, data = wavfile.read(pathlib.Path("resources/monkees-1969-05-10-I'm-a-Believer.wav"))
length = data.shape[0] / samplerate

print(f"length = {length}")

sounddevice.play(data, samplerate=samplerate)
sounddevice.wait()


