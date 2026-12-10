# ecg-fpga-accelerator
Multichannel ECG processing on FPGA (in progress)


# Multichannel Biomedical Signal Processing Accelerator

This is a FPGA project to filter multichannel ECG signals, detect heartbeats and report heart rate.

I'm building this to learn digital design in SystemVerilog on a medical signal processing problem!

## My planned data flow

Recorded ECG → UART → FPGA (filters → beat detection) → heart rate on laptop

## My roadmap

- [ ] Python reference model (floating-point, then fixed-point)
- [ ] FIR filter in SystemVerilog with a testbench
- [ ] Full filter chain
- [ ] 8-channel processing with a shared multiply-accumulate unit
- [ ] Beat detection
- [ ] Hardware demo on an FPGA board

## Status

Python reference model complete: noise analysis, floating-point filtering, and a bit-exact fixed-point 61-tap FIR (Q15, 27-bit accumulator, round and saturate). The fixed-point model matches floating point to within 0.5 ADC steps. SystemVerilog implementation has not started.

## Project structure

- `python/`: reference model
- `rtl/`: SystemVerilog design files
- `testbench/`: SystemVerilog tests
- `vectors/`: input and expected output files
- `docs/`: plots, notes and bit widths

## Setup

Create and activate a virtual environment.

Mac:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows (Command Prompt):

```bash
py -m venv .venv
.venv\Scripts\activate.bat
```

Then install the packages:

```bash
python -m pip install -r requirements.txt
```

## Data

Recordings come from PhysioNet, starting with the [MIT-BIH Arrhythmia Database](https://physionet.org/content/mitdb/1.0.0/). It has two channels per recording, so multichannel testing will need another dataset, such as PTB-XL.

This project is for learning only and is not a medical device.