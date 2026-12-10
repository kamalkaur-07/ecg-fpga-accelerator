import numpy as np
from scipy.signal import firwin

FS = 360
N_TAPS = 61
F = 15
OUT_BITS = 16

def make_taps():
    taps = firwin(N_TAPS, 40, fs=FS)
    return np.round(taps * 2**F).astype(np.int64)

def fir_fixed(x, taps_q):
    acc = np.convolve(x.astype(np.int64), taps_q)[:len(x)]
    shifted = (acc + (1 << (F-1))) >> F
    y = np.clip(shifted, -2**(OUT_BITS - 1), 2**(OUT_BITS - 1) - 1)
    return y
