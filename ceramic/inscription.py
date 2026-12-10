def next_mark(present, offset):
    if present == 0:
        return 'FIRST', offset
    if present >> 4:
        return 'SEALED', None
    return 'FINAL', present | (offset << 4)
