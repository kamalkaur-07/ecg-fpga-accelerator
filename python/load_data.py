import wfdb
import numpy as np
import matplotlib.pyplot as plt
record = wfdb.rdrecord('100', pn_dir='mitdb', sampto = 3600)
annotation = wfdb.rdann('100', 'atr', pn_dir='mitdb', sampto = 3600)
print(record.fs)
print(record.sig_name)
print(annotation.sample)
print(annotation.symbol)
signal = record.p_signal[:,0]
time = np.arange(len(signal)) / record.fs
plt.plot(time, signal)
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.title('ECG Signal')
is_beat = np.isin(annotation.symbol, ['N', 'A'])
beats = annotation.sample[is_beat]
plt.scatter(beats / record.fs, signal[beats], color='red')
plt.show()