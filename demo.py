from ceramic.frame import pack
from ceramic.line import Line


def main():
    line = Line(1)
    station = line.dock.mount(0)
    first = line.handset.send(station, 15)
    stage, value = line.review([0], 100)[0]
    print(f'receipt={first} stage={stage} count={value}')
    ok = (first, stage, value) == ('FIRST', 'FIRST', 85)
    original = line.strip.sense(0)
    bad = line.handset.relay(station, b'F1\x01\xf0')
    stage, value = line.review([0], 100)[0]
    same = original == line.strip.sense(0)
    print(f'receipt={bad} same_byte={same} stage={stage} count={value}')
    ok &= (bad, same, stage, value) == ('BAD_FRAME', True, 'FIRST', 85)
    final = line.handset.relay(station, pack(4))
    stage, value = line.review([0], 100)[0]
    print(f'receipt={final} stage={stage} count={value}')
    ok &= (final, stage, value) == ('FINAL', 'FINAL', 96)
    original = line.strip.sense(0)
    sealed = line.handset.send(station, 1)
    same = original == line.strip.sense(0)
    print(f'receipt={sealed} same_byte={same}')
    print(f'tag={line.strip.sense(0):02x}')
    line.dock.eject()
    return int(not (ok and sealed == 'SEALED' and same))


if __name__ == '__main__':
    raise SystemExit(main())
