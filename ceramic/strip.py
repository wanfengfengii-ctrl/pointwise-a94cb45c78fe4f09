class Strip:
    def __init__(self, places):
        if type(places) is not int or places < 1:
            raise ValueError('empty strip')
        self.__cells = bytearray(places)

    @property
    def capacity(self):
        return len(self.__cells)

    def sense(self, place):
        if not 0 <= place < self.capacity:
            raise IndexError(place)
        return self.__cells[place]

    def pulse(self, place, mask):
        present = self.sense(place)
        if not 0 <= mask <= 255:
            raise ValueError('pulse width')
        self.__cells[place] = present | mask
