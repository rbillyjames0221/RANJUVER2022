import pathlib
import unittest

from RanPort.Converters.bytecrypt import OriginalByteCrypt, ByteCryptError, source_directory


class OriginalByteCryptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cipher = OriginalByteCrypt()

    def test_source_tables_are_all_43_invertible_modes(self):
        self.assertEqual(len(self.cipher.modes), 43)
        self.assertEqual(len(self.cipher.source_sha256), 64)
        original = bytes(range(256)) + bytes([0, 255, 17, 100, 42])
        for mode in self.cipher.modes:
            with self.subTest(mode=mode):
                encoded = self.cipher.encode(mode, original)
                self.assertEqual(self.cipher.decode(mode, encoded), original)
        self.assertEqual(self.cipher.encode("NONE", original), original)

    def test_missing_and_unknown_tables_are_not_guessed(self):
        with self.assertRaises(ByteCryptError):
            self.cipher.decode("NONEXISTENT", b"hello")
        with self.assertRaises(ByteCryptError):
            OriginalByteCrypt(pathlib.Path("/tmp/not-original-ran-source"))

    def test_source_files_exist_in_legacy_tree(self):
        self.assertTrue((source_directory() / "ByteCrypt.cpp").is_file())


if __name__ == "__main__":
    unittest.main()
