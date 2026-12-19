import tempfile
import unittest
from pathlib import Path

from scripts.common import load_approved_source_ids


class RightsApprovalTests(unittest.TestCase):
    def test_only_explicitly_approved_sources_are_eligible(self):
        content = (
            "source_id,title,license,permission_evidence,rights_status\n"
            "SRC_OK,Contributor submission,CC0,Written consent reference,approved_for_redistribution\n"
            "SRC_PENDING,External corpus,CC-BY-NC-4.0,Card declares license,pending_review\n"
            "SRC_MISSING,Unknown source,,,approved_for_redistribution\n"
        )
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sources.csv"
            path.write_text(content, encoding="utf-8")
            self.assertEqual(load_approved_source_ids(path), {"SRC_OK"})


if __name__ == "__main__":
    unittest.main()
