import json
import unittest
from catalog import A, B, CAT, validate, profile, closure, audit, HERE


class Registry(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((CAT / "systems.json").read_text())

    def test_source_files(self):
        root = HERE.parents[1]
        audit(self.data, A if (root / "include/atlas_plan.h").exists() else B, root)

    def test_profile(self):
        result = profile(self.data, B, [81])
        self.assertIn(80, result["resolved"])
        self.assertIn(81, result["review"])
        self.assertNotIn(94, result["resolved"])
        self.assertNotIn(81, profile(self.data, A, [81])["review"])
        self.assertIn(165, profile(self.data, B, [165])["review"])

    def test_reject_conflicts_and_unknowns(self):
        for bad in ([79, 81], [999], [False], ["078"]):
            with self.assertRaises(ValueError):
                profile(self.data, B, bad)

    def test_indirect_conflict(self):
        records = validate(self.data)
        records[7]["requires"] = [81]
        with self.assertRaises(ValueError):
            closure(records, [7, 79], self.data["exclusive"])

    def test_cycle(self):
        self.data["systems"][0]["requires"] = [2]
        with self.assertRaises(ValueError):
            validate(self.data)

    def test_duplicate(self):
        self.data["systems"][0]["id"] = 2
        with self.assertRaises(ValueError):
            validate(self.data)

    def test_invalid_optional(self):
        self.data["systems"][0]["optional"] = [999]
        with self.assertRaises(ValueError):
            validate(self.data)


if __name__ == "__main__":
    unittest.main()
