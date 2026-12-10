MAGIC = b'F1'
SIZE = 4


class FrameError(ValueError):
    pass


def pack(offset):
    if type(offset) is not int or not 0 <= offset < 16:
        raise ValueError('offset')
    return MAGIC + bytes((1, offset))


def unpack(data):
    if len(data) != SIZE or data[:2] != MAGIC or data[2] != 1 or data[3] > 15:
        raise FrameError('invalid calibration ticket')
    return data[3]
