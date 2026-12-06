# The pretend person, one sensor reading (in cm) per frame, 25 frames a second.
#   1 s   nobody there (819 cm is what the real sensor reports when out of range)
#   3 s   walks in from 150 cm to 10 cm
#   2 s   stays close at 10 cm
#   6 s   leaves (out of range again)

FRAMES_PER_SECOND = 25

READINGS = (
    [819.0] * (1 * FRAMES_PER_SECOND)
    + [150 - i * 140 / 75 for i in range(3 * FRAMES_PER_SECOND)]
    + [10.0] * (2 * FRAMES_PER_SECOND)
    + [819.0] * (6 * FRAMES_PER_SECOND)
)

_readings = iter(READINGS)


class Done(Exception):
    """Raised when the scenario runs out of readings, to stop code.py's loop."""


def next_distance():
    try:
        return next(_readings)
    except StopIteration:
        raise Done
