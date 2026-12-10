class ProgrammingError(Exception):
    pass


def program(contact, target):
    before = contact.sense()
    if not 0 <= target <= 255 or before & ~target:
        raise ProgrammingError('unreachable byte')
    contact.pulse(target ^ before)
    if contact.sense() != target:
        raise ProgrammingError('readback differs')
