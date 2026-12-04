# Noise notes

## Record 100: 
- The original spectrum already has a clear spike at 60 Hz (powerline hum).
- Most of the signal's power is below 40 Hz.
- Zoomed in to 1 second, there are small, fast wiggles around the heartbeat

- Record 103: ____
- Record 105: ____
- Record 108: ____

## Added noise test
I added three kinds of noise to record 100:
- Slow drift: a 0.3 Hz sine wave, 0.3 mV
- Powerline hum: a 60 Hz sine wave, 0.1 mV
- Random noise at a small level

Compared with the original, the drift showed up at the far left of the spectrum,
the hum as a much stronger spike at 60 Hz, and the random noise mostly above
about 55 Hz.

## What the filters need to do
- Remove slow drift (high-pass filter)
- Remove 60 Hz hum (notch filter)
- Reduce high-frequency noise (low-pass filter)
- Keep the heartbeat shape, especially the tall QRS spike