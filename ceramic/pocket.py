class Pocket:
    def __init__(self, wire):
        if not isinstance(wire, bytes) or len(wire) != 1:
            raise ValueError('one tag per pocket')
        self.wire = wire
        self.reads = 0

    def sense(self):
        self.reads += 1
        return self.wire[0]
