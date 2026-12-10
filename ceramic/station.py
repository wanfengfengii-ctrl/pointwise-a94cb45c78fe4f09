from .frame import FrameError
from .intake import Intake
from .marker import Marker


class Station:
    def __init__(self, contact):
        self.intake = Intake()
        self.marker = Marker(contact)

    def feed(self, chunk):
        self.intake.feed(chunk)

    def end(self):
        try:
            offset = self.intake.finish()
        except FrameError:
            return 'BAD_FRAME'
        return self.marker.accept(offset)
