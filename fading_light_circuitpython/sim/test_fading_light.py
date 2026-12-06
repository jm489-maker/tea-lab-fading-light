# Plain assert tests for ../code.py, using the stand-in hardware in this folder.
# No extra libraries needed.
#
#   cd fading_light_circuitpython/sim
#   python3 test_fading_light.py

import os
import time

import neopixel
import scenario

CODE_PY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code.py")
FPS = scenario.FRAMES_PER_SECOND

FULL_GLOW = (80, 44, 13)
FLOOR = 0.25
OUT_OF_RANGE = 819.0   # what the real sensor reports when nobody is there


def run(readings):
    """Run code.py once with these sensor readings (cm, one per frame).

    Returns one record per frame: (seconds, level, list of pixel colours).
    """
    now = [0.0]
    time.monotonic = lambda: now[0]

    def sleep(seconds):
        now[0] += seconds

    time.sleep = sleep

    frames = []
    code_globals = {"__name__": "__main__", "print": lambda *args: None}

    def show(pixels):
        if "level" in code_globals:   # skip the blank frame shown at startup
            frames.append((now[0], code_globals["level"], list(pixels)))

    neopixel.NeoPixel.show = show
    scenario._readings = iter(readings)
    try:
        exec(compile(open(CODE_PY).read(), CODE_PY, "exec"), code_globals)
    except scenario.Done:
        pass
    return frames


def is_amber(color):
    """Amber here means all three channels on, with red > green > blue."""
    r, g, b = color
    return r > g > b > 0


def test_full_glow_beyond_100_cm():
    for distance in (150.0, 120.0, OUT_OF_RANGE):
        frames = run([distance] * (3 * FPS))
        for seconds, level, pixels in frames:
            assert level == 1.0, (distance, seconds, level)
            assert all(c == FULL_GLOW for c in pixels), (distance, seconds, pixels[0])


def test_floor_stays_amber_and_never_below_025():
    walk_in = [150 - i * 140 / (3 * FPS) for i in range(3 * FPS)]
    frames = run(walk_in + [10.0] * (3 * FPS) + [5.0] * FPS)
    lowest = min(level for _, level, _ in frames)
    assert lowest >= FLOOR - 1e-9, lowest
    assert abs(lowest - FLOOR) < 1e-9, "never reached the floor: {}".format(lowest)
    for seconds, level, pixels in frames:
        for color in pixels:
            assert is_amber(color), (seconds, level, color)


def test_recovers_within_4_seconds():
    close = [10.0] * (3 * FPS)
    frames = run(close + [OUT_OF_RANGE] * (6 * FPS))
    left_at = len(close) / FPS   # the moment the person steps back
    at_floor = [lvl for t, lvl, _ in frames if t <= left_at]
    assert abs(at_floor[-1] - FLOOR) < 1e-9, at_floor[-1]
    full_again = [t for t, lvl, px in frames if t > left_at and lvl >= 1.0 and px[0] == FULL_GLOW]
    assert full_again, "never recovered to full glow"
    recovery = full_again[0] - left_at
    assert recovery <= 4.0, recovery
    return recovery


if __name__ == "__main__":
    test_full_glow_beyond_100_cm()
    print("PASS  full glow is (80, 44, 13) beyond 100 cm")
    test_floor_stays_amber_and_never_below_025()
    print("PASS  faintest light stays amber and the level never drops below 0.25")
    seconds = test_recovers_within_4_seconds()
    print("PASS  recovers to full glow {:.2f} s after the person steps back".format(seconds))
    print("All tests passed.")
