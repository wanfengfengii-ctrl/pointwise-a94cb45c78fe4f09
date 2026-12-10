class ReadContact:
    def __init__(self, strip, place):
        if not 0 <= place < strip.capacity:
            raise IndexError(place)
        self._strip = strip
        self._place = place

    def sense(self):
        return self._strip.sense(self._place)


class WriteContact(ReadContact):
    def pulse(self, mask):
        self._strip.pulse(self._place, mask)
