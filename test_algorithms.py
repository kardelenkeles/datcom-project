import unittest
import utils

class TestUtils(unittest.TestCase):
    def test_parity_even(self):

        self.assertEqual(utils.calculate_parity('A', 'even'), '0')
        self.assertEqual(utils.calculate_parity('C', 'even'), '1')

    def test_parity_odd(self):

        self.assertEqual(utils.calculate_parity('A', 'odd'), '1')
        self.assertEqual(utils.calculate_parity('C', 'odd'), '0')

    def test_2d_parity(self):

        data = "AB"
        result = utils.calculate_2d_parity(data, cols=8)
        self.assertEqual(result, "00|00000011")

    def test_crc32(self):
        data = "HELLO"
        crc = utils.calculate_crc(data, 'crc32')
        self.assertIsNotNone(crc)
        self.assertNotEqual(crc, "0")

    def test_checksum(self):
        data = "HELLO"
        chk = utils.calculate_checksum(data)
        self.assertIsNotNone(chk)

    def test_hamming(self):
        data = "A" # 01000001
        encoded = utils.hamming_encode(data)
        self.assertIsNotNone(encoded)

if __name__ == '__main__':
    unittest.main()
