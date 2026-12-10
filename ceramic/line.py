from .dock import Dock
from .emitter import Handset
from .remote import inspect_tags
from .strip import Strip
from .transfer import lift


class Line:
    def __init__(self, places):
        self.strip = Strip(places)
        self.dock = Dock(self.strip)
        self.handset = Handset()

    def file(self, place, packet):
        station = self.dock.mount(place)
        try:
            return self.handset.relay(station, packet)
        finally:
            self.dock.eject()

    def review(self, places, raw):
        return inspect_tags(lift(self.strip, places), raw)
