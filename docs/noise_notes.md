# Noise notes

## Record 100: 
- The original spectrum already has a clear spike at 60 Hz (powerline hum).
- Most of the signal's power is below 40 Hz.
- Zoomed in to 1 second, there are small, fast wiggles around the heartbeat

## Added noise test on record 100
I added:
- Slow drift: 0.3 Hz sine wave, 0.3 mV
- Powerline hum: 60 Hz sine wave, 0.1 mV
- Small random noise

Compared with the original, the drift appeared at the far left of the spectrum,
the hum as a much stronger spike at 60 Hz, and the random noise mostly above
about 55 Hz.

## Other records:
- Record 103: mostly clean, with noise mainly in the V2 channel.
- Record 105: heavy noise and artifact, plus some abnormal beats (PVCs).
- Record 108: considerable noise and baseline shifts in the V1 channel, and
  several kinds of irregular beats.

Source: https://www.physionet.org/physiobank/database/html/mitdbdir/records.htm

## What the filters need to do
- Remove slow drift (high-pass)
- Remove 60 Hz hum (notch)
- Reduce high-frequency noise (low-pass)
- Keep the heartbeat shape, especially the tall QRS spike