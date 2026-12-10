# FIR filter specification

Low-pass, 61 taps, symmetric, 40 Hz cutoff, 360 Hz sampling rate.

| Signal | Width (bits) | Signed | Meaning |
|---|---|---|---|
| Input x | 16 (11 used) | yes | Raw ADC value minus baseline (1024) |
| Coefficient h | 16 | yes | Q15: value = integer / 2^15 |
| Product | 32 | yes | x times h |
| Accumulator | 27 (minimum) | yes | Sum of 61 products; worst-case bound 54,804,480 |
| Output y | 16 | yes | (accumulator + 2^14) >> 15, then saturate |

Initial state: all history is zero after reset.
Rounding: round to nearest (add 2^14 before shifting right by 15).
Overflow: saturate to -32768..32767.

Measured against floating point on record 100 (60 seconds):
- Max error: 0.502 units (2.5 microvolts)
- RMS error: 0.288 units
- Saturated samples: 0

Why I chose 15 fractional bits: Error stops improving after about 12 bits, but the stopband keeps improving (-51.6 dB at 12 bits, -56.5 dB at 15), and 15 fits the 16-bit multipliers anyway, so fewer bits would not save hardware.