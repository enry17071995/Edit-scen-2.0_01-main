import unittest

import Decodifica_Hex_to_Bin as DHTB
from services.decoder_service import decode_bg_header_from_hex


def bits_to_hex(bits: str) -> str:
    padded = bits + ("0" * ((4 - (len(bits) % 4)) % 4))
    return f"{int(padded, 2):0{len(padded)//4}X}"


class TestDecodingCore(unittest.TestCase):
    def test_hex_to_bits_pulisce_caratteri(self):
        bits = DHTB.hex_to_bits(" A1, 0F \n")
        self.assertEqual(bits, "1010000100001111")

    def test_decode_bg_header_from_hex(self):
        # Q_UPDOWN=1, M_VERSION=1, Q_MEDIA=1, N_PIG=2, N_TOTAL=3,
        # M_DUP=2, M_MCOUNT=5, NID_C=10, NID_BG=12
        bits = (
            "1"
            + f"{1:07b}"
            + "1"
            + f"{2:03b}"
            + f"{3:03b}"
            + f"{2:02b}"
            + f"{5:08b}"
            + f"{10:010b}"
            + f"{12:014b}"
        )
        telegram_hex = bits_to_hex(bits)
        header = decode_bg_header_from_hex(telegram_hex)

        self.assertEqual(header["Q_UPDOWN"], 1)
        self.assertEqual(header["M_VERSION"], 1)
        self.assertEqual(header["Q_MEDIA"], 1)
        self.assertEqual(header["N_PIG"], 2)
        self.assertEqual(header["N_TOTAL"], 3)
        self.assertEqual(header["M_DUP"], 2)
        self.assertEqual(header["M_MCOUNT"], 5)
        self.assertEqual(header["NID_C"], 10)
        self.assertEqual(header["NID_BG"], 12)


if __name__ == "__main__":
    unittest.main()
