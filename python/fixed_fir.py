import wfdb
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firwin, lfilter, freqz

record = wfdb.rdrecord('100', pn_dir='mitdb', sampto=21600, physical=False)
fs = record.fs
raw = record.d_signal[:, 0].astype(np.int64)

print(record.adc_gain, record.baseline, record.adc_res)
print(raw.min(), raw.max())
# gain = [200.0, 200.0], baseline = [1024, 1024], resolution = [11, 11] bits, raw minimum = 885, raw maximum = 1234

x = raw - raw[0]
print(x.min(), x.max())

print( 200.0, 1000 / record.adc_gain[0], 'microvolts')
# One step = 5 microvolts, Gain  = 200.0

N_TAPS = 61
taps = firwin(N_TAPS, 40, fs=fs)
F = 15
taps_q = np.round(taps * 2**F).astype(np.int64)
print(taps_q.max(), taps_q.min())
print(taps_q.sum(), 2**F)

dc_error = taps_q.sum() / 2**F - 1.0
print('Gain error at DC:', dc_error)
w, h_float = freqz(taps, 1.0, worN=4096, fs=fs)
w, h_q = freqz(taps_q / 2**F, 1.0, worN=4096, fs=fs)
plt.figure()
plt.plot(w, 20 * np.log10(np.abs(h_float) + 1e-12), label='Float')
plt.plot(w, 20 * np.log10(np.abs(h_q) + 1e-12), label='Fixed (Q15)')
plt.xlabel('Frequency [Hz]')
plt.ylabel('Magnitude [dB]')
plt.title('Low-pass response')
plt.ylim(-120, 5)
plt.legend()
plt.grid(True)
plt.show()

n = 100
acc = 0
for k in range(N_TAPS):
    acc += taps_q[k] * x[n - k]
print(acc)

acc_all = np.convolve(x, taps_q)[:len(x)]
print(acc_all[100] == acc)

bound = np.sum(np.abs(taps_q)) * 1024
bits_needed = int(np.ceil(np.log2(bound + 1))) + 1
print(bound, bits_needed)

biggest = np.abs(acc_all).max()
print(biggest, int(np.ceil(np.log2(biggest + 1))) + 1)
# worst case bound:54804480, bits needed: 27
# Biggest value seen in real data 7814323, bits it needed 24.
shifted = (acc_all + (1 << (F - 1))) >> F

y_fixed = np.clip(shifted, -2**F, 2**F - 1)
sat_count = np.sum(shifted != y_fixed)
print('Saturated samples:', sat_count)

y_float = lfilter(taps, 1.0, x.astype(float))
err = y_fixed - y_float
print('Max error:', np.max(np.abs(err)))
print('RMS error:', np.sqrt(np.mean(err**2)))

step_uv = 1000 / record.adc_gain[0]
max_error_uv = np.max(np.abs(err)) * step_uv
rms_error_uv = np.sqrt(np.mean(err**2)) * step_uv

print('Max error in microvolts:', max_error_uv)
print('RMS error in microvolts:', rms_error_uv)

plt.figure()
time = np.arange(len(x)) / fs
plt.plot(time, y_float, label='Floating-point filter')
plt.plot(time, y_fixed, label='Fixed-point filter', alpha=0.7)
plt.xlim(10,13)
plt.xlabel('Time [s]')
plt.ylabel('Amplitude [ADC units]')
plt.legend()
plt.grid(True)
plt.show()

plt.figure()
plt.plot(time, err)

plt.xlabel('Time (seconds)')
plt.ylabel('Error (ADC steps)')
plt.title('Fixed-Point FIR Filter Error')
plt.grid(True)
plt.show()

sqnr = 20 * np.log10(np.sqrt(np.mean(y_float**2)) / np.sqrt(np.mean(err**2)))
print('SQNR (dB):', sqnr)

for F_try in [4, 6, 8, 10, 12, 15]:
    h_q = np.round(taps * 2**F_try).astype(np.int64)
    acc = np.convolve(x, h_q)[:len(x)]
    y = (acc + (1 << (F_try - 1))) >> F_try
    e = y - y_float
    w, h = freqz(h_q / 2**F_try, 1.0, worN=4096, fs=fs)
    stop = 20 * np.log10(np.max(np.abs(h[w >= 60])) + 1e-12)
    print(F_try, np.max(np.abs(e)), np.sqrt(np.mean(e**2)), stop)

