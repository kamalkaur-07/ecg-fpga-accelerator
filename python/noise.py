import wfdb
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
record = wfdb.rdrecord('100', pn_dir='mitdb', sampto = 21600)
fs = record.fs
signal = record.p_signal[:,0]
time = np.arange(len(signal)) / fs
freqs, power = welch(signal, fs=fs, nperseg=2700)
print(len(signal))
plt.plot(time, signal)
plt.xlabel('Time (s)')
plt.ylabel('Amplitude (mV)') 
plt.title('ECG Signal')
plt.show()

plt.figure()
plt.semilogy(freqs, power)
plt.xlim(0, 100)
plt.xlabel('Frequency (Hz)')
plt.ylabel('Power')
plt.title('Record 100 spectrum')
plt.show()
# most of the power is concentrated at 60 Hz, which is the power line frequency. This is a common source of noise in ECG signals.
drift = 0.3 * np.sin(2 * np.pi * 0.3 * time)
hum = 0.1 * np.sin(2 * np.pi * 60 * time)
rng = np.random.default_rng(0)
random_noise = 0.02 * rng.standard_normal(len(signal))
noisy = signal + drift + hum + random_noise
freqs_noisy, power_noisy = welch(noisy, fs=fs, nperseg=8 * fs)
plt.figure()
plt.semilogy(freqs, power, label='Original')
plt.semilogy(freqs_noisy, power_noisy, label='Noisy')
plt.xlim(0, 100)
plt.xlabel('Frequency (Hz)')
plt.ylabel('Power')
plt.legend()
plt.show()