def decode(image):
    if image == 0:
        return 'EMPTY', None
    final = image >> 4
    if final:
        return 'FINAL', final
    return 'FIRST', image & 15
