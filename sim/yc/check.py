#!/usr/bin/env python3
"""Demodulates the chroma dumped by tb.sv as a TV does: phase and level against the burst."""
import math, subprocess, sys

COLORS = [("red", 1, 0, 0), ("green", 0, 1, 0), ("blue", 0, 0, 1),
          ("yellow", 1, 1, 0), ("cyan", 0, 1, 1), ("magenta", 1, 0, 1)]

def run(inc, pal, burst, hsw, length):
    start, end_n, end_p = burst
    word = start << 20 | end_n << 10 | end_p
    subprocess.run(["./obj_dir/Vtb", f"+inc={inc}", f"+pal={pal}", f"+burst={word}",
                    f"+hsw={hsw}", f"+len={length}"], check=True, capture_output=True)
    lines = {}
    for row in open("c.txt"):
        line, i, n, c = map(int, row.split())
        lines.setdefault(line, []).append((i, n, c - 128))
    w = 2 * math.pi * inc / 2 ** 40
    def demod(samples):
        z = sum(c * complex(math.cos(w * n), -math.sin(w * n)) for _, n, c in samples)
        return 2 * z / len(samples)
    worst_hue = worst_sat = 0.0
    length_seen = 0
    for line in range(2, 24):
        data = lines[line]
        on = [i for i, _, c in data if i < 700 and abs(c) > 8]
        length_seen = max(length_seen, on[-1] - on[0] + 1)
        burst_z = demod([s for s in data if on[0] + 8 <= s[0] < on[-1] - 8])
        pic = demod([s for s in data if 800 <= s[0] < 2900])
        name, r, g, b = COLORS[(line // 2) % 6]
        y = 0.299 * r + 0.587 * g + 0.114 * b
        u, v = 0.492 * (b - y), 0.877 * (r - y)
        rel = math.degrees(math.atan2((pic / burst_z).imag, (pic / burst_z).real))
        hue = math.degrees(math.atan2(v, u))
        if pal:
            # burst at +135 / -135 degrees from U, V inverted on the alternate lines
            diffs = [(rel - (s * hue - s * 135) + 180) % 360 - 180 for s in (1, -1)]
            err = min(diffs, key=abs)
            want = math.hypot(u, v) / (0.15 / 0.7)
        else:
            err = (rel - (hue - 180) + 180) % 360 - 180
            want = math.hypot(u, v) / 0.20
        sat = abs(pic) / abs(burst_z) / want - 1
        worst_hue = max(worst_hue, abs(err))
        worst_sat = max(worst_sat, abs(sat))
    return worst_hue, worst_sat, length_seen


# the settings of analogizer_layer.sv and core_top.sv, as the RTL holds them
import os, re

CLOCK = [52263896, 53600000]          # NTSC speed, native speed
FSC = [315e6 / 88, 4433618.75]
FPGA = os.path.join("..", "..", "src", "fpga")

def settings():
    core = open(os.path.join(FPGA, "core", "core_top.sv")).read()
    layer = open(os.path.join(FPGA, "analogizer", "analogizer_layer.sv")).read()
    names = {(0, 0): "NTSC_PHASE_INC", (0, 1): "PAL_PHASE_INC", (1, 0): "NTSC_PHASE_INC_ALT", (1, 1): "PAL_PHASE_INC_ALT"}
    inc = {k: int(re.search(r"\.%s +\( 40'd(\d+)" % n, core).group(1)) for k, n in names.items()}
    burst = {(int(n), int(r), int(p)): (int(a), int(b), int(c))
             for n, r, p, a, b, c in re.findall(r"3'b(\d)_(\d)_(\d): yc_burst <= \{7'd(\d+), 10'd(\d+), +10'd(\d+)\};", layer)}
    assert len(burst) == 8
    return inc, burst

def main():
    inc, burst = settings()
    errors = 0
    for speed in (0, 1):
      for rot in (0, 1):
        for pal in (0, 1):
            clock = CLOCK[speed]
            hsw, length = (246, 3322) if rot else (256, 3328)
            step = inc[speed, pal]
            fsc = step * clock / 2 ** 40
            ok_f = abs(fsc / FSC[pal] - 1) < 1e-6
            b = burst[speed, rot, pal]
            hue, sat, seen = run(step, pal, b, hsw, length)
            start_us = (hsw + b[0]) / clock * 1e6
            cycles = seen * fsc / clock
            ok = ok_f and hue < 4 and sat < 0.08 and abs(start_us - (5.6 if pal else 5.3)) < 0.1 \
                and abs(cycles - (10 if pal else 9)) < 0.6
            errors += not ok
            print(f"speed {speed} {'rotated' if rot else 'native '} {'PAL ' if pal else 'NTSC'}: "
                  f"subcarrier {fsc / 1e6:.6f} MHz, burst at {start_us:.2f} us, {cycles:.1f} cycles, "
                  f"hue error {hue:.1f} deg, saturation error {sat * 100:.1f} %  {'ok' if ok else 'FAIL'}")
    print("FAIL" if errors else "PASS")
    sys.exit(bool(errors))

if __name__ == "__main__":
    main()
