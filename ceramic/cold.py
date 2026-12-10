import sys
from .bench import Bench
from .pocket import Pocket
from .reply import render


def scan(source, output, raw):
    bench = Bench()
    while True:
        wire = source.read(1)
        if not wire:
            return
        reading = bench.inspect(Pocket(wire), raw)
        print(render(reading), file=output)


if __name__ == '__main__':
    scan(sys.stdin.buffer, sys.stdout, int(sys.argv[1]))
