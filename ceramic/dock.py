from .contacts import WriteContact
from .station import Station


class Dock:
    def __init__(self, strip):
        self.strip = strip
        self.station = None

    def mount(self, place):
        if self.station is not None:
            raise RuntimeError('socket occupied')
        self.station = Station(WriteContact(self.strip, place))
        return self.station

    def eject(self):
        self.station = None
