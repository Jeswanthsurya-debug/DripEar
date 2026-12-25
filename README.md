# DripEar
Turn your phone into a water leak meter. DripEar listens to a dripping tap, counts the drops and estimates litres wasted per day, month and year. No extra hardware, no API key.
# DripEar: hear what your leak wastes
**Track:** Healthcare & Environmental

## Problem
A dripping tap is easy to ignore because nobody can picture how much it wastes.

## What it does
Listens to the drops (or lets you tap along), estimates litres per day, month and year, keeps a leak log, tracks water saved by fixes and writes a report for maintenance.

## How it works
Web Audio API: high-pass filter, peak detection with an adaptive noise floor, then drop rate from recent intervals.
Litres per day = drops per minute × 1440 × drop size (mL) ÷ 1000. Drop size defaults to 0.25 mL and can be calibrated.

## Highlights
- Confidence score from how regular the drop timing is
- Live rhythm chart and ripple on each drop
- Shareable report card image

- Before and after proof of a repair
- Cost estimate across many taps
- Leak severity grade, read aloud and CSV export
- One-tap showcase using clearly labelled demo data

## Built with
HTML, CSS, JavaScript, Web Audio API, Canvas, localStorage. Built with AI assistance (Claude).

## Limits
Results are estimates. Noisy rooms can cause false counts.

## Demo video (under 3 minutes)
1. 0:00 Show a dripping tap: "How much is this wasting?"
2. 0:20 Press Listen with the phone near a steel plate under the tap.
3. 1:00 Show the litres, bucket and yearly number.
4. 1:30 Calibrate with a 5 mL spoon.
5. 2:00 Save, fix, mark fixed, show litres saved.


## Credits
Background shader: LiquidFormBackground from ThreeUI by Meng To, MIT License, Copyright (c) 2026 Meng To. https://github.com/MengTo/threeui

## Python cross-check
`verify.py` counts drops in a WAV recording, as a second opinion on the browser count. It is a separate, optional tool; the web app itself records nothing.
