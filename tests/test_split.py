import unittest
from scripts.split_dataset import assign_groups


class SourceGroupedSplitTests(unittest.TestCase):
    def setUp(self):
        self.groups = {
            "SRC_A": [{"source_id": "SRC_A", "id": "1"}, {"source_id": "SRC_A", "id": "2"}],
            "SRC_B": [{"source_id": "SRC_B", "id": "3"}],
            "SRC_C": [{"source_id": "SRC_C", "id": "4"}, {"source_id": "SRC_C", "id": "5"}],
            "SRC_D": [{"source_id": "SRC_D", "id": "6"}],
        }

    def test_sources_never_cross_splits(self):
        result = assign_groups(self.groups, (0.8, 0.1, 0.1), 42)
        memberships = {}
        for split, rows in result.items():
            for row in rows:
                memberships.setdefault(row["source_id"], set()).add(split)
        self.assertTrue(all(len(splits) == 1 for splits in memberships.values()))
        self.assertEqual(set(memberships), set(self.groups))

    def test_all_three_splits_receive_a_source(self):
        result = assign_groups(self.groups, (0.8, 0.1, 0.1), 42)
        self.assertTrue(all(result[name] for name in ("train", "validation", "test")))

    def test_seed_makes_assignment_reproducible(self):
        first = assign_groups(self.groups, (0.8, 0.1, 0.1), 17)
        second = assign_groups(self.groups, (0.8, 0.1, 0.1), 17)
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
