"""One-byte write-once tag codec for the kiln witness strip.

A tag starts at 0x00 and the programming pulse can only set bits
(``cell |= mask``).  After a power cycle / bench change the review bench has
nothing but this single byte, so the byte alone must distinguish

* ``0x00``            -> EMPTY (no correction value),
* a FIRST ticket      -> (FIRST, first offset f in 0..15),
* a FINAL ticket     -> (FINAL, final offset g in 0..15).

The two offsets are independent (every pair ``(f, g)`` can occur on one
tag), offsets of zero must still be recognised, and every FINAL byte has to
be a bitwise superset of the FIRST byte written on that same tag.

FIRST codes are sparse pair words: the four bits of ``f`` are split into two
2-bit halves ``l = f & 3`` and ``h = f >> 2``; the code sets one one-hot bit
in the low quartet (``1 << l``) and one in the high quartet
(``1 << (4 + h)``).  Every FIRST code is non-zero and has exactly two set
bits, leaving plenty of reachable supersets for the FINAL write.

The FINAL codebook assigns every transition ``(f, g)`` a deterministic
superset of the FIRST code of ``f``.  Its reverse map is the pure decoder
used by the review bench; the builder guarantees that one byte never carries
two different FINAL offsets.
"""

from typing import Optional, Tuple

StageReading = Tuple[str, Optional[int]]


def first_code(offset: int) -> int:
    """Codeword written for the initial inspection with ``offset``."""
    if type(offset) is not int or not 0 <= offset < 16:
        raise ValueError('offset')
    return (1 << (offset & 0x03)) | (1 << (4 + (offset >> 2)))


FIRST_CODES = tuple(first_code(f) for f in range(16))
FIRST_OFFSET = {code: f for f, code in enumerate(FIRST_CODES)}


def _build_final_codebook():
    """Assign ``FINAL_TARGETS[f][g]`` and the byte -> g reverse map."""
    final_targets = [[0] * 16 for _ in range(16)]
    final_offset = {}
    # FIRST words and the blank byte are owned by the first/empty classes.
    reserved = set(FIRST_CODES) | {0}

    for f, base in enumerate(FIRST_CODES):
        supersets = [byte for byte in range(256) if (byte & base) == base]
        for g in range(16):
            chosen = None
            for byte in supersets:
                known = final_offset.get(byte)
                if known is not None:
                    # Reuse a FINAL byte only when it encodes this same g;
                    # a different label means the byte is unavailable.
                    if known == g:
                        chosen = byte
                        break
                    continue
                if byte in reserved:
                    # Blank or a FIRST code (or an already reserved target).
                    continue
                chosen = byte
                break
            if chosen is None:  # pragma: no cover - 64 supersets per FIRST code
                raise RuntimeError('cannot allocate final tag code')
            final_targets[f][g] = chosen
            final_offset[chosen] = g
            reserved.add(chosen)

    return final_targets, final_offset


FINAL_TARGETS, FINAL_OFFSET = _build_final_codebook()


def final_code_for(present: int, offset: int) -> int:
    """Target byte for the final inspection of a tag holding ``present``."""
    if type(offset) is not int or not 0 <= offset < 16:
        raise ValueError('offset')
    f = FIRST_OFFSET[present]
    return FINAL_TARGETS[f][offset]


def decode(image: int) -> StageReading:
    """Decode one sensed tag byte into ``(stage, offset)``.

    EMPTY carries ``offset is None``; FIRST/FINAL carry an integer offset in
    ``0..15``.  Bytes that the writer can never produce are rejected rather
    than silently misread.
    """
    if image == 0:
        return 'EMPTY', None
    if image in FINAL_OFFSET:
        return 'FINAL', FINAL_OFFSET[image]
    if image in FIRST_OFFSET:
        return 'FIRST', FIRST_OFFSET[image]
    raise ValueError(f'unknown tag image: {image:#04x}')
