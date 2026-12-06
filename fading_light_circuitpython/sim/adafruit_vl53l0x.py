# Stand-in for the VL53L0X distance sensor library.
# Each reading comes from the pretend walk in scenario.py.

import scenario


class VL53L0X:
    def __init__(self, i2c):
        pass

    @property
    def distance(self):
        return scenario.next_distance()
