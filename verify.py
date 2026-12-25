"""Cross-check DripEar: count drops in a WAV recording of a dripping tap.
Usage: python3 verify.py drip.wav [drop_ml]   (no extra packages needed)"""
import array, math, sys, wave

def find_drops(samples, rate, gap=0.22, min_level=0.06):
    a = math.exp(-2 * math.pi * 700 / rate)          # 700 Hz high-pass
    prev_x = prev_y = 0.0
    step, floor, last, peak, drops = rate // 100, 0.005, -gap, 0.0, []
    for i, x in enumerate(samples):
        prev_y = a * (prev_y + x - prev_x)
        prev_x = x
        peak = max(peak, abs(prev_y))
        if (i + 1) % step == 0:                      # every 10 ms
            t, need = i / rate, max(min_level, floor * 4)
            if peak > need and t - last > gap:
                drops.append(t)
                last = t
            floor = floor * 0.98 + min(peak, need) * 0.02
            peak = 0.0
    return drops

def load(path):
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2:
            sys.exit("Please use a 16-bit WAV file.")
        data = array.array("h", w.readframes(w.getnframes()))
        if sys.byteorder == "big":
            data.byteswap()
        return [v / 32768 for v in data[::w.getnchannels()]], w.getframerate()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    drops = find_drops(*load(sys.argv[1]))
    if len(drops) < 3:
        sys.exit(f"Only {len(drops)} drops found. Record closer and longer.")
    per_min = 60 * (len(drops) - 1) / (drops[-1] - drops[0])
    ml = float(sys.argv[2]) if len(sys.argv) > 2 else 0.25
    per_day = per_min * 1440 * ml / 1000
    print(f"Drops found: {len(drops)}\nDrops a minute: {per_min:.1f}")
    print(f"Litres a day: {per_day:.1f}\nLitres a year: {per_day * 365:,.0f}")
