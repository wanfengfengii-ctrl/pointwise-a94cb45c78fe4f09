from .frame import FrameError, SIZE, unpack


class Intake:
    def __init__(self):
        self.prefix = bytearray()
        self.over = False

    def feed(self, chunk):
        room = SIZE - len(self.prefix)
        if len(chunk) > room:
            self.over = True
        self.prefix.extend(chunk[:room])

    def finish(self):
        try:
            if self.over:
                raise FrameError('trailing data')
            return unpack(self.prefix)
        finally:
            self.prefix.clear()
            self.over = False
