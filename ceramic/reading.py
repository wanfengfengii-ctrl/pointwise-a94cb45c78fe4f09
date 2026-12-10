from typing import NamedTuple, Optional


class Reading(NamedTuple):
    stage: str
    corrected: Optional[int]


def measure(raw, stage, offset):
    if type(raw) is not int:
        raise TypeError('integer count required')
    if stage == 'EMPTY':
        return Reading(stage, None)
    return Reading(stage, raw - offset)
