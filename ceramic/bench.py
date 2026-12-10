from .decoder import decode
from .reading import measure


class Bench:
    def inspect(self, contact, raw):
        image = contact.sense()
        stage, offset = decode(image)
        return measure(raw, stage, offset)
