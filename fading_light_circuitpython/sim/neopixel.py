# Stand-in for the neopixel library. Instead of driving real LEDs,
# it keeps the colours in a list so the simulation can print them.

GRB = "GRB"


class NeoPixel(list):
    def __init__(self, pin, n, **kwargs):
        super().__init__([(0, 0, 0)] * n)
        self.shows = 0

    def fill(self, color):
        for i in range(len(self)):
            self[i] = color

    def show(self):
        self.shows += 1
