# Filter notes

| Filter | Type | Setting | Why |
|---|---|---|---|
| High-pass | IIR, order 2 | 0.5 Hz | Reduce slow baseline drift |
| Notch | IIR, Q = 30 | 60 Hz | Remove powerline hum |
| Low-pass | FIR, 61 taps | 40 Hz | Reduce high-frequency noise |

Delay from the low-pass: 30 samples (about 83 ms)

What worked: The 60 Hz spike is gone, high-frequency noise is much lower,
and the baseline stays centered near zero.

What is still imperfect: The 0.3 Hz drift is reduced to about a third, not
removed. Noise at the same frequencies as the heartbeat also remains.