import unittest
from ceramic.bench import Bench
from ceramic.burner import ProgrammingError, program
from ceramic.contacts import WriteContact
from ceramic.emitter import Handset
from ceramic.frame import pack
from ceramic.line import Line
from ceramic.pocket import Pocket
from ceramic.strip import Strip


class InstrumentTests(unittest.TestCase):
    def test_blank_and_read_budget(self):
        pocket = Pocket(bytes(1))
        self.assertEqual(Bench().inspect(pocket, -8), ('EMPTY', None))
        self.assertEqual(pocket.reads, 1)

    def test_pulses_are_permanent_and_local(self):
        strip = Strip(2)
        contact = WriteContact(strip, 1)
        program(contact, 0x81)
        with self.assertRaises(ProgrammingError):
            program(contact, 0x80)
        self.assertEqual((strip.sense(0), strip.sense(1)), (0, 0x81))

    def test_transfer(self):
        line = Line(3)
        self.assertEqual(line.file(1, pack(3)), 'FIRST')
        self.assertEqual(line.file(1, pack(7)), 'FINAL')
        self.assertEqual(line.file(2, pack(9)), 'FIRST')
        self.assertEqual(line.review([2, 0, 1], 2),
                         [('FIRST', -7), ('EMPTY', None), ('FINAL', -5)])
        old = line.strip.sense(1)
        self.assertEqual(line.file(1, pack(6)), 'SEALED')
        self.assertEqual(line.strip.sense(1), old)

    def test_frame_at_every_cut(self):
        good = pack(7)
        for cut in range(len(good) + 1):
            line = Line(1)
            station = line.dock.mount(0)
            station.feed(good[:cut])
            self.assertEqual(line.strip.sense(0), 0)
            station.feed(good[cut:])
            self.assertEqual(line.strip.sense(0), 0)
            self.assertEqual(station.end(), 'FIRST')

    def test_refusals(self):
        good = pack(5)
        invalid = [b'G1\x01\x05', b'F1\x02\x05', b'F1\x01\x10', good + b'X']
        invalid.extend(good[:i] for i in range(len(good)))
        line = Line(1)
        station = line.dock.mount(0)
        handset = Handset(1)
        self.assertEqual(handset.send(station, 15), 'FIRST')
        old = line.strip.sense(0)
        for frame in invalid:
            self.assertEqual(handset.relay(station, frame), 'BAD_FRAME')
            self.assertEqual(line.strip.sense(0), old)
        self.assertEqual(handset.send(station, 5), 'FINAL')
        self.assertEqual(line.review([0], 100), [('FINAL', 95)])
        self.assertEqual(handset.relay(station, invalid[0]), 'BAD_FRAME')
