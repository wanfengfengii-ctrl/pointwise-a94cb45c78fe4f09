from .burner import program
from .inscription import next_mark


class Marker:
    def __init__(self, contact):
        self.contact = contact

    def accept(self, offset):
        receipt, target = next_mark(self.contact.sense(), offset)
        if target is not None:
            program(self.contact, target)
        return receipt
