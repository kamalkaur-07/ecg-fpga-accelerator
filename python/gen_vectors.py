import os
import numpy as np
import wfdb
from scipy.signal import lfilter, firwin
from fir_model import make_taps, fir_fixed, F, FS

taps_q = make_taps()

# Test 1: real ECG
record = wfdb.rdrecord('100', pn_dir='mitdb', sampto=2000, physical=False)
x_ecg = record.d_signal[:, 0].astype(np.int64) - record.d_signal[0, 0].astype(np.int64)

# Test 2: impulse
x_impulse = np.zeros(200, dtype=np.int64)
x_impulse[0] = 1000

# Test 3: random noise
rng = np.random.default_rng(1)
x_noise = rng.integers(-1024, 1024, size=2000)

# Test 4: saturation
worst = np.where(taps_q[::-1] >= 0, 32767, -32768)
negworst = np.clip(-worst, -32768, 32767)
gap = np.zeros(70, dtype=np.int64)
x_sat = np.concatenate([worst, gap, negworst, gap])

def write_hex(path, values, bits=16):
    digits = bits // 4
    with open(path, 'w') as f:
        for v in values:
            f.write(f'{int(v) & ((1 << bits)  - 1):0{digits}x}\n')

def read_hex(path, bits=16):
    vals = []
    with open(path) as f:
        for line in f:
            v = int(line.strip(), 16)
            if v >= 2**(bits - 1):
                v -= 2**bits
            vals.append(v)
    return np.array(vals, dtype=np.int64)

os.makedirs('vectors', exist_ok=True)

tests = {'ecg': x_ecg, 'impulse': x_impulse, 'noise': x_noise, 'saturate': x_sat}

for name, x in tests.items():
    y = fir_fixed(x, taps_q)
    write_hex(f'vectors/{name}_in.hex', x)
    write_hex(f'vectors/{name}_out.hex', y)
    assert np.array_equal(read_hex(f'vectors/{name}_in.hex'), x)
    assert np.array_equal(read_hex(f'vectors/{name}_out.hex'), y)
    print(name, len(x), 'samples; output from', y.min(), 'to', y.max())

write_hex('vectors/taps.hex', taps_q)
y_imp = fir_fixed(x_impulse, taps_q)
print('Peak at index', np.argmax(y_imp), 'value', y_imp.max())
print('Symmetric:', np.array_equal(y_imp[:61], y_imp[:61][::-1]))
print('Zero after the filter:', np.all(y_imp[61:] == 0))

y_imp = fir_fixed(x_impulse, taps_q)
print('Peak at index', np.argmax(y_imp), 'value', y_imp.max())
print('Symmetric:', np.array_equal(y_imp[:61], y_imp[:61][::-1]))
print('Zero after the filter:', np.all(y_imp[61:] == 0))

y_sat = fir_fixed(x_sat, taps_q)
print('Saturated outputs:', np.sum((y_sat == 32767) | (y_sat == -32768)))

y_float = lfilter(firwin(61, 40, fs=FS), 1.0, x_ecg.astype(float))
err = fir_fixed(x_ecg, taps_q) - y_float
print('ECG max error vs float:', np.max(np.abs(err)))
