from .contacts import ReadContact


def lift(strip, places):
    data = bytearray()
    for place in places:
        contact = ReadContact(strip, place)
        data.append(contact.sense())
    return bytes(data)
