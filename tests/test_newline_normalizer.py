import tempfile
import unittest
from pathlib import Path
from newline_normalizer import convert_bytes, convert_file

class NewlineTests(unittest.TestCase):
    def test_lf_to_crlf(self): self.assertEqual(convert_bytes(b"a\nb\n","crlf"),b"a\r\nb\r\n")
    def test_mixed_to_lf(self): self.assertEqual(convert_bytes(b"a\r\nb\rc\nd","lf"),b"a\nb\nc\nd")
    def test_mixed_to_cr(self): self.assertEqual(convert_bytes(b"a\r\nb\nc","cr"),b"a\rb\rc")
    def test_no_final_newline_preserved(self): self.assertEqual(convert_bytes(b"tail","lf"),b"tail")
    def test_empty(self): self.assertEqual(convert_bytes(b"","crlf"),b"")
    def test_unicode_and_bom_preserved(self): self.assertEqual(convert_bytes(b"\xef\xbb\xbf\xe6\x97\xa5\n","lf"),b"\xef\xbb\xbf\xe6\x97\xa5\n")
    def test_invalid_utf8_rejected(self):
        with self.assertRaisesRegex(ValueError,"valid UTF-8"): convert_bytes(b"\xff","lf")
    def test_invalid_style_rejected(self):
        with self.assertRaises(ValueError): convert_bytes(b"a","native")
    def test_source_remains_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            src=Path(tmp)/"in.txt"; dst=Path(tmp)/"out.txt"; original=b"a\r\nb"; src.write_bytes(original)
            convert_file(src,dst,"lf"); self.assertEqual(src.read_bytes(),original); self.assertEqual(dst.read_bytes(),b"a\nb")
    def test_same_path_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"same.txt"; path.write_bytes(b"a\r\n")
            with self.assertRaisesRegex(ValueError,"different paths"): convert_file(path,path,"lf")

if __name__=="__main__": unittest.main()
