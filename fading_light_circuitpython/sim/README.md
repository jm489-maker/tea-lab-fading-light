# Simulation of the CircuitPython port

This folder runs `../code.py` on a laptop, without the Arduino, the sensor or the LED strip. It is how the Python port was checked. **The port has not run on the real board.**

## How to run it

You need Python 3 and nothing else (no libraries to install).

```bash
cd fading_light_circuitpython/sim
python3 walk_in.py
```

It finishes in under a second and prints a line every 0.25 seconds of simulated time, like this:

```
t =  3.64 s  distance cm: 31  level: 0.26  pixel 0: (7, 4, 1)  pixel 4: (5, 3, 1)
```

- `distance cm` and `level` are code.py's own print line.
- `pixel 0` is a normal block of the strip and `pixel 4` a thinned block, as (red, green, blue).

To run the tests (full glow, amber 0.25 floor, recovery within 4 s), run `python3 test_fading_light.py` in this folder; it prints PASS for each check.

## What it simulates

`scenario.py` is a pretend person, one reading per frame at 25 frames a second:

| Time | What the person does | What the light should do |
|---|---|---|
| 0 to 1 s | Nobody there (out of range) | Full amber glow, (80, 44, 13) |
| 1 to 4 s | Walks in from 150 cm to 10 cm | Fades, with every other block of 4 pixels dimmer |
| 4 to 6 s | Stays at 10 cm | Holds at the 0.25 floor, still amber, (7, 4, 1) |
| 6 to 12 s | Walks away (out of range) | Comes back slowly to full glow in about 3 seconds |

## The files

| File | What it stands in for |
|---|---|
| `board.py` | CircuitPython's `board` module (pin D5 and I2C) |
| `neopixel.py` | The NeoPixel library: keeps colours in a list instead of lighting LEDs |
| `adafruit_vl53l0x.py` | The VL53L0X sensor: returns readings from `scenario.py` |
| `scenario.py` | The pretend person's distances |
| `walk_in.py` | Runs `../code.py` with a pretend clock and prints the results |

`code.py` is not changed to run here. Because the stand-in files sit next to `walk_in.py`, Python finds them first, in place of the real CircuitPython libraries.

## What it does not check

- That the real pins, I2C bus and libraries behave the same way as the stand-ins.
- Real sensor noise, or real timing on the board.
- What the colours look like on the actual strip.
