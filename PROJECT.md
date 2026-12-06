# Tea Lab: Fading Light, project description

Final project for **Useless Machines** and **CS 0001 Intro to Python** (Prof. Matthew Zeidenberg), due December 14, 2026.

## What the sign does

Tea Lab: Fading Light is an LED sign shaped like a beaker. It glows a warm tea amber when nobody is near. A distance sensor watches the space in front of it, and the closer a person comes, the less light they get. When they step away, the light slowly comes back.

It is a "useless machine": the one thing that makes people want to come closer, the light, is exactly what they lose by coming closer.

| Distance | Arduino sketch (C++) | Python port (CircuitPython) |
|---|---|---|
| Nobody within 1 m | Bright, steady amber glow | Bright, steady amber glow |
| 1 m to 30 cm | Fades the closer you get, with more and more flicker | Fades smoothly, and every other block of 4 pixels dims a little more |
| Under 30 cm | Glitches: dead pixels, colour sparks, torn blocks, brief blackouts | Stays at a calm 25 percent amber floor, never off |
| Stepping away | Slowly comes back, about 4 seconds from dim to full | Slowly comes back, about 3 to 4 seconds |

## Hardware

- Arduino Nano 33 IoT (3.3V logic, native USB). A new board, bought December 6, seated on a screw terminal board, with a second new board as a spare
- Adafruit VL53L0X time-of-flight distance sensor on I2C: SDA on A4, SCL on A5
- LED strip, 5V, data on **D5** through a 220 Ω resistor. Strip type (WS2812B or WS2812E): to confirm. LED count: to confirm (the code uses 80)
- 1000 µF capacitor across the strip's + and −
- Power for the strip: Voltaic V25 battery (how it connects and its output rating: to confirm). The earlier breadboard build used a 36 W adapter set to 5V
- The strip, the Arduino and the sensor share one ground

`wiring-record.md` is the wire-by-wire record of the breadboard build, now updated to data pin D5 and the battery. Its Hardware status section lists what has been confirmed on the new board and what is still to confirm.

## The two versions

### 1. Arduino sketch (C++): `fading_light/fading_light.ino`

This is the version that has run on real hardware. In November it ran on the original board with the strip (data on D6 then). On December 6 it was uploaded to the new board (Verify successful) and the sensor readings were checked; the strip has not been tested on the new board yet. It reads the sensor about 25 times a second, smooths the reading, and sets the light level. All tunable numbers are constants at the top of the file.

**How to run it**

1. In the Arduino IDE (2.3.11 was used), install the libraries **Adafruit NeoPixel** (1.15.6) and **Adafruit VL53L0X** (1.2.5), accepting all dependencies.
2. Plug in the Arduino over USB and choose **Arduino NANO 33 IoT** in Select Board.
3. Open `fading_light/fading_light.ino`, click Verify, then Upload.
4. Open the Serial Monitor at 115200 baud to see the distance and light level.
5. Power the strip at 5V.

To shut down: disconnect the strip's power first, then the USB.

### 2. Python port (CircuitPython): `fading_light_circuitpython/code.py`

A port of the same idea to CircuitPython, written with Claude Code (prompts 15 and 16 in `prompts.md`; my Intro to Python professor allows AI-written code). It uses the same sensor, pins, colour and speeds, but a calmer behaviour: no glitches or blackouts, a 25 percent amber floor, and an optional "thinning" pattern. Every tunable number is a named constant at the top of the file.

**Important: the Python port was checked only in a simulation on my computer. It has never run on the real board.** The simulation replaced the board, sensor and strip with small stand-in modules, then walked a pretend person in and out. The level fell from 1.00 to the 0.25 floor, the colour at the floor stayed amber (7, 4, 1), and the light recovered to full in about 3 seconds.

**How it would be run** (not yet done successfully, see below)

1. Install CircuitPython for the Arduino Nano 33 IoT, following the official instructions at https://circuitpython.org/board/arduino_nano_33_iot/ exactly.
2. Copy `adafruit_vl53l0x.mpy`, `neopixel.mpy`, `adafruit_pixelbuf.mpy` and the `adafruit_bus_device/` folder from the Adafruit CircuitPython library bundle into `CIRCUITPY/lib`.
3. Copy `code.py` onto the `CIRCUITPY` drive. It starts on its own.
4. Open a serial console to see `distance cm: …  level: …` printed four times a second.

## What happened on December 5: the board failure

I tried to install CircuitPython on the Nano 33 IoT so the Python port could run on the real sign.

- I used `bossac` from Homebrew with the CircuitPython 10.3.2 `.bin` file: `bossac -p cu.usbmodem101 -e -w -v -R` and the file, without an offset option.
- The erase finished. The write then failed at 0% with "SAM-BA operation failed".
- After that, the board no longer appeared on my Mac. A second attempt failed the same way.
- A second Nano 33 IoT also stopped appearing after I tried the same steps.

**Cause: not confirmed.** My best explanation is that the erase wiped or damaged the bootloader, the small program that lets the board receive new code over USB. Without it, the Mac cannot see the board.

**What I did next:** I am not using CircuitPython for the final sign. On December 6 I bought two new Nano 33 IoT boards. The new board is recognized by my Mac and takes uploads from the Arduino IDE only (no CircuitPython, bossac or Burn Bootloader). I uploaded a test sketch and then `fading_light.ino`, and the sensor readings follow my hand in the Serial Monitor. The strip and battery have not been connected to the new board yet. The two original boards are still unresponsive. All my code was already safe on GitHub, so no work was lost.

**What I learned**

- Read the official install page for the exact board before flashing firmware, and follow its steps and file type exactly. The CircuitPython page for this board offers both `.uf2` and `.bin` files and describes a UF2 bootloader. I used the `.bin` with a generic `bossac` command instead.
- An erase is not undoable. A command with `-e` (erase) is worth a second look before pressing Enter, especially without an offset.
- Try one board first. When the first board failed, I repeated the same steps on a second board, and lost that one too.
- A simulation is useful for checking logic, but it is not the same as running on the hardware. The port's behaviour is checked; its use of the real pins and libraries is not.
- Keeping everything in git and on GitHub meant a hardware failure cost me boards, not code.
- Before buying, one cheap check is to double-tap the reset button on each board and see whether a port appears. If it doesn't, a board without a working bootloader generally needs a hardware programmer to recover.

## Files

| File | What it is |
|---|---|
| `fading_light/fading_light.ino` | The Fading Light sketch (C++), the version that runs the sign |
| `fading_light_circuitpython/code.py` | The CircuitPython port (simulated only) |
| `presence_chase/presence_chase.ino` | Earlier version: a rainbow chase when someone comes near, held for 10 seconds |
| `wiring-record.md` | Every wire, breadboard row and pin, checked one by one |
| `prompts.md` | Every prompt given to Claude Code since November 24, word for word, with what changed and the commit |
| `CLAUDE.md` | The rules Claude Code follows in this repository |
| `README.md` | Short overview and upload steps for the sketch |

## How AI was used

I worked with Claude Code in this repository. Each prompt is logged word for word in `prompts.md`, with one sentence on what changed and the commit message. The earliest work (checking the wiring and writing the first two sketches, November 19 and 20) happened before the prompt log existed and is not in it. Commit `1dd044e` (changing the LED pin from 6 to 5) is my own edit, made on GitHub.
