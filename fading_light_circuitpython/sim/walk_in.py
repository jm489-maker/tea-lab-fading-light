# Runs ../code.py on a laptop with stand-in hardware and a pretend person.
#
#   cd fading_light_circuitpython/sim
#   python3 walk_in.py
#
# code.py itself is not changed. Its own print lines (distance and level,
# every 0.25 s) are shown with the simulated time and two pixel colours:
# pixel 0 (a normal block) and pixel 4 (a thinned block).

import builtins
import os
import runpy
import time

import scenario

CODE_PY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code.py")

# A pretend clock: no real waiting, but time moves forward when code.py sleeps.
_now = [0.0]
time.monotonic = lambda: _now[0]


def _sleep(seconds):
    _now[0] += seconds


time.sleep = _sleep

_real_print = builtins.print
_globals = {}


def _print(*args, **kwargs):
    pixels = _globals.get("pixels")
    colors = ""
    if pixels is not None:
        colors = "  pixel 0: {}  pixel 4: {}".format(pixels[0], pixels[4])
    _real_print("t = {:5.2f} s  {}{}".format(_now[0], " ".join(str(a) for a in args), colors))


builtins.print = _print


# runpy.run_path returns the globals only at the end, so watch them as code.py runs.
class _Watch(dict):
    def __setitem__(self, key, value):
        super().__setitem__(key, value)
        _globals[key] = value


_real_print("Simulating code.py: 1 s nobody, 3 s walk in, 2 s close, 6 s walk away")
try:
    exec(compile(open(CODE_PY).read(), CODE_PY, "exec"), _Watch(__name__="__main__"))
except scenario.Done:
    pass
finally:
    builtins.print = _real_print
print("Done.")
