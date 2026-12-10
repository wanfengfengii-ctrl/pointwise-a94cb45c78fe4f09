def transmit(station, chunks):
    for chunk in chunks:
        station.feed(chunk)
    return station.end()


def fragments(packet, width):
    if width < 1:
        raise ValueError('link width')
    for start in range(0, len(packet), width):
        yield packet[start:start + width]
