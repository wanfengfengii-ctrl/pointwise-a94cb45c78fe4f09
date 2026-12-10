from .decoder import decode, final_code_for, first_code


def next_mark(present, offset):
    """Decide the receipt and the unreachable-byte target for one ticket.

    ``present`` is the byte currently on the tag.  Returns
    ``(receipt, target)`` where ``target is None`` means the tag must not be
    programmed (a sealed tag).  Programming is always OR-only, so every
    returned target is a bitwise superset of ``present``.
    """
    stage, _current = decode(present)
    if stage == 'EMPTY':
        return 'FIRST', first_code(offset)
    if stage == 'FIRST':
        return 'FINAL', final_code_for(present, offset)
    return 'SEALED', None
