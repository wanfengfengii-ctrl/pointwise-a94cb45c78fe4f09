import json
from .reading import Reading


def render(reading):
    return json.dumps(reading._asdict(), separators=(',', ':'))


def parse(text):
    fields = json.loads(text)
    stage = fields['stage']
    count = fields['corrected']
    if stage == 'EMPTY' and count is None:
        return Reading(stage, count)
    if stage in ('FIRST', 'FINAL') and type(count) is int:
        return Reading(stage, count)
    raise ValueError('invalid bench reading')
