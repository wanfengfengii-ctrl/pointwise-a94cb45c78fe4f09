from .cable import fragments, transmit
from .frame import pack


class Handset:
    def __init__(self, width=2):
        if width < 1:
            raise ValueError('link width')
        self.width = width

    def send(self, station, offset):
        return self.relay(station, pack(offset))

    def relay(self, station, packet):
        return transmit(station, fragments(packet, self.width))
