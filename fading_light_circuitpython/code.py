# Tea Lab: Fading Light (CircuitPython)
#
# A port of fading_light/fading_light.ino for the Arduino Nano 33 IoT,
# so the sign runs on its own battery with no laptop attached.
#
# The beaker glows when nobody is near. As someone walks closer than 100 cm,
# the light degrades smoothly, down to a 25 percent floor at 30 cm and closer.
# It falls quickly as someone approaches and recovers slowly when they leave.
# No glitches, no blackouts, no random sparks. The light never turns fully off.
#
# Hardware
#   VL53L0X time of flight sensor on I2C: SDA = A4 (board.SDA), SCL = A5 (board.SCL)
#   WS2812B strip data on D5 (board.D5) through a 220 ohm resistor
#   The strip is powered separately from the Voltaic battery, sharing ground.
#
# Libraries to copy into CIRCUITPY/lib from the Adafruit CircuitPython bundle:
#   adafruit_vl53l0x.mpy, neopixel.mpy, adafruit_pixelbuf.mpy, adafruit_bus_device/

import time

import board
import neopixel
import adafruit_vl53l0x

# ---------------- Settings you can tune ----------------
LED_PIN = board.D5        # strip data pin
LED_COUNT = 80            # confirm against the real strip
MAX_BRIGHTNESS = 80       # brightest the sign ever gets (0 to 255)

BASE_COLOR = (255, 140, 40)   # warm tea amber
GAMMA = 2.6                   # gamma correction curve (lower = brighter dim end)

FAR_CM = 100              # farther than this: full steady glow
NEAR_CM = 30              # this close or closer: the LOWEST_LEVEL floor
OUT_OF_RANGE_CM = 200     # readings over this count as nobody there
NOISE_CM = 3              # readings under this are sensor noise, ignored

SMOOTHING = 0.3           # move this fraction of the way toward each new reading
FADE_SPEED = 0.08         # most the level can drop per frame (fast)
RECOVER_SPEED = 0.01      # most the level can rise per frame (slow, about 4 s)
LOWEST_LEVEL = 0.25       # dimmest the glow ever gets (0 to 1)
MIN_GLOW = 0.06           # gamma floor: keeps red, green and blue all lit, so the dimmest light stays amber

FRAME_SECONDS = 0.04      # about 25 frames (and sensor readings) a second
PRINT_SECONDS = 0.25      # how often to print distance and level

# Thinning: as the light degrades, every other block of pixels dims further,
# like a low resolution image. Set THIN_ENABLED = False to turn it off.
THIN_ENABLED = True
THIN_BLOCK = 4            # pixels per block in the pattern
THIN_STRENGTH = 0.5       # how much the thinned blocks dim at the floor (0 to 1)
# --------------------------------------------------------

# Gamma lookup table: 256 entries, built once at startup.
# Our eyes are much more sensitive to changes in dim light than in bright light,
# so a straight line from 0 to 255 looks like it jumps at the dark end. Raising
# each value to the power GAMMA bends the line so the fade looks even. Working
# that out takes time on a small board, so we calculate all 256 answers once
# here and later just look them up: GAMMA_TABLE[i] is the corrected value for i.
GAMMA_TABLE = bytearray(
    int(((i / 255) ** GAMMA) * 255 + 0.5) for i in range(256)
)


def glow_color(brightness):
    """Amber scaled by brightness (0 to 1), gamma corrected. Never fully off.

    Gamma is applied to the brightness first, then the amber is scaled to
    MAX_BRIGHTNESS, so full glow is (80, 44, 13) and fades look even to the eye.
    MIN_GLOW lifts the bottom of the curve so dim values keep all three
    channels on (amber, not red) and the light never turns fully off.
    """
    corrected = GAMMA_TABLE[int(brightness * 255)] / 255
    corrected = MIN_GLOW + (1.0 - MIN_GLOW) * corrected
    scale = corrected * MAX_BRIGHTNESS / 255
    r = int(BASE_COLOR[0] * scale + 0.5)
    g = int(BASE_COLOR[1] * scale + 0.5)
    b = int(BASE_COLOR[2] * scale + 0.5)
    return (r, g, b)


pixels = neopixel.NeoPixel(
    LED_PIN, LED_COUNT, brightness=1.0, auto_write=False,
    pixel_order=neopixel.GRB,
)
pixels.fill((0, 0, 0))
pixels.show()

try:
    i2c = board.I2C()  # SDA = A4, SCL = A5
    sensor = adafruit_vl53l0x.VL53L0X(i2c)
except (RuntimeError, ValueError, OSError):
    # Sensor failed at startup: light pixel 0 red and stop.
    pixels[0] = (255, 0, 0)
    pixels.show()
    while True:
        time.sleep(1)

smoothed_cm = float(FAR_CM)   # filtered distance to the nearest person
level = 1.0                   # how much light is showing (1 = full glow)
last_print = time.monotonic()


def read_distance():
    """Read the sensor once and move smoothed_cm toward the reading."""
    # smoothed_cm is created outside this function. Without the word global,
    # assigning to it here would make a new local variable that disappears when
    # the function ends. With global, the function changes the shared one.
    global smoothed_cm
    try:
        cm = sensor.distance
    except (OSError, RuntimeError):
        cm = None
    if cm is None or cm > OUT_OF_RANGE_CM:
        cm = OUT_OF_RANGE_CM          # failed or out of range: nobody there
    elif cm < NOISE_CM:
        return                         # noise: keep the last value
    # Smoothing: (cm - smoothed_cm) is the gap between the new reading and the
    # value we had. We close only SMOOTHING (30 percent) of that gap each time,
    # so one odd reading barely moves the light, but a real change wins within
    # a few readings. For example, from 100 cm a reading of 50 moves us to 85.
    smoothed_cm += (cm - smoothed_cm) * SMOOTHING


def update_level():
    """Move level toward its target: fast going down, slow coming back."""
    global level   # change the shared level, not a local copy (see read_distance)
    closeness = (FAR_CM - smoothed_cm) / (FAR_CM - NEAR_CM)
    closeness = min(max(closeness, 0.0), 1.0)   # 0 far away, 1 at NEAR_CM
    target = 1.0 - closeness * (1.0 - LOWEST_LEVEL)
    if target < level:
        level -= min(FADE_SPEED, level - target)
    else:
        level += min(RECOVER_SPEED, target - level)


def render():
    """Fill the strip: a steady glow, thinned in blocks as the light degrades."""
    color = glow_color(level)
    if not THIN_ENABLED or level >= 1.0:
        pixels.fill(color)
    else:
        degrade = (1.0 - level) / (1.0 - LOWEST_LEVEL)   # 0 calm, 1 at the floor
        thin_color = glow_color(level * (1.0 - THIN_STRENGTH * degrade))
        for i in range(LED_COUNT):
            pixels[i] = thin_color if (i // THIN_BLOCK) % 2 else color
    pixels.show()


while True:
    frame_start = time.monotonic()

    read_distance()
    update_level()
    render()

    now = time.monotonic()
    if now - last_print >= PRINT_SECONDS:
        last_print = now
        print("distance cm: {:.0f}  level: {:.2f}".format(smoothed_cm, level))

    spare = FRAME_SECONDS - (time.monotonic() - frame_start)
    if spare > 0:
        time.sleep(spare)
