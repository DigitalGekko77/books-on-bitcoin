import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HEX_32 = re.compile(r"^[0-9a-f]{64}$")


class ManifestTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads((ROOT / "manifest.json").read_text("utf-8"))

    def test_unique_confirmed_inscriptions(self):
        works = self.manifest["works"]
        self.assertEqual(len({work["inscription_id"] for work in works}), len(works))
        self.assertTrue(all(work["status"] == "confirmed" for work in works))

    def test_hash_and_transaction_formats(self):
        for work in self.manifest["works"]:
            self.assertRegex(work["block_hash"], HEX_32)
            self.assertRegex(work["commit_txid"], HEX_32)
            self.assertRegex(work["reveal_txid"], HEX_32)
            self.assertRegex(work["content_sha256"], HEX_32)
            self.assertEqual(work["inscription_id"], work["reveal_txid"] + "i0")


if __name__ == "__main__":
    unittest.main()
