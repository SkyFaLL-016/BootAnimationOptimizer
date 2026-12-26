import hashlib
import io
import unittest
from unittest.mock import patch
import zipfile
from tools import build_module as b

class BuilderTests(unittest.TestCase):
    def test_reject_unknown(self):
        with self.assertRaises(ValueError):
            b.build(b'unknown')

    def test_preserve_frames(self):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w') as z:
            z.writestr('desc.txt', b.ORIGINAL)
            z.writestr('part0/frame.png', b'fixture')
        data = buf.getvalue()
        with patch.object(b, 'EXPECTED', hashlib.sha256(data).hexdigest()):
            result = b.build(data)
        with zipfile.ZipFile(io.BytesIO(result)) as z:
            self.assertIsNone(z.testzip())
            with zipfile.ZipFile(io.BytesIO(z.read('system/media/bootanimation.zip'))) as a:
                self.assertEqual(a.read('desc.txt'), b.OPTIMIZED)
                self.assertEqual(a.read('part0/frame.png'), b'fixture')
                self.assertIsNone(a.testzip())
