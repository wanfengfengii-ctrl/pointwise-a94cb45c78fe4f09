from ceramic.frame import pack
from ceramic.line import Line


def main():
    line = Line(1)
    first = line.file(0, pack(15))
    a = line.review([0], 100)[0]
    before = line.strip.sense(0)
    final = line.file(0, pack(0))
    b = line.review([0], 100)[0]
    after = line.strip.sense(0)
    print(f'{first} byte={before:02x} stage={a.stage} count={a.corrected}')
    print(f'{final} byte={after:02x} stage={b.stage} count={b.corrected}')
    if (first, final, a, b, before == after) == ('FIRST', 'FINAL', ('FIRST', 85), ('FIRST', 85), True):
        print('FINAL_ZERO_READ_AS_FIRST')
        return 1
    return int((first, final, a, b) != ('FIRST', 'FINAL', ('FIRST', 85), ('FINAL', 100)))


if __name__ == '__main__':
    raise SystemExit(main())
