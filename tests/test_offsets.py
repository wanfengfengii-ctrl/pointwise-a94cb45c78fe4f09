import unittest
from ceramic.bench import Bench
from ceramic.frame import pack
from ceramic.line import Line
from ceramic.pocket import Pocket
from ceramic.transfer import lift


class OffsetTests(unittest.TestCase):
    def test_all_visits(self):
        line = Line(256)
        places = range(256)
        self.assertEqual(line.strip.capacity, 256)
        for place in places:
            self.assertEqual(line.file(place, pack(place // 16)), 'FIRST')
        first_bytes = lift(line.strip, places)
        first_readings = line.review(places, 100)
        receipts = [line.file(i, pack(i % 16)) for i in places]
        final_bytes = lift(line.strip, places)
        final_readings = line.review(places, 100)
        third = [line.file(i, pack(1)) for i in places]
        after_third = lift(line.strip, places)
        for i in places:
            with self.subTest(first=i // 16, final=i % 16):
                self.assertEqual(first_readings[i], ('FIRST', 100 - i // 16))
                self.assertEqual(receipts[i], 'FINAL')
                self.assertEqual(final_readings[i], ('FINAL', 100 - i % 16))
                self.assertEqual(first_bytes[i] & ~final_bytes[i], 0)
                self.assertEqual(third[i], 'SEALED')
                self.assertEqual(after_third[i], final_bytes[i])
                for image, expected in ((first_bytes[i], first_readings[i]),
                                        (final_bytes[i], final_readings[i])):
                    contact = Pocket(bytes([image]))
                    self.assertEqual(Bench().inspect(contact, 100), expected)
                    self.assertEqual(contact.reads, 1)

    def test_pause_reject_resume(self):
        line = Line(1)
        station = line.dock.mount(0)
        self.assertEqual(line.handset.send(station, 15), 'FIRST')
        image = line.strip.sense(0)
        station.feed(pack(0))
        self.assertEqual(line.review([0], 100), [('FIRST', 85)])
        station.feed(b'X')
        self.assertEqual(station.end(), 'BAD_FRAME')
        self.assertEqual(line.strip.sense(0), image)
        self.assertEqual(line.handset.send(station, 0), 'FINAL')
        self.assertEqual(line.review([0], 100), [('FINAL', 100)])
