import subprocess
import sys
from .reply import parse


def inspect_tags(wire, raw):
    run = subprocess.run([sys.executable, '-B', '-m', 'ceramic.cold', str(raw)],
                         input=wire, stdout=subprocess.PIPE, check=True)
    readings = [parse(line) for line in run.stdout.splitlines()]
    if len(readings) != len(wire):
        raise ValueError('incomplete bench reply')
    return readings
