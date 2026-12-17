"""Regression fixtures for Module10; no external packages required."""

import unittest

from Module10.ex0.lambda_spells import (
    artifact_sorter,
    mage_stats,
    power_filter,
    spell_transformer,
)


class LambdaSpellsTests(unittest.TestCase):
    def setUp(self):
        self.mages = [{"name": "A", "power": 5}, {"name": "B", "power": 10}]

    def test_sort_and_filter(self):
        self.assertEqual(artifact_sorter(self.mages), self.mages[::-1])
        self.assertEqual(self.mages[0]["name"], "A")
        self.assertEqual(power_filter(self.mages, 10), self.mages[1:])

    def test_transform(self):
        self.assertEqual(spell_transformer(["fire", "ice"]), ["* fire *", "* ice *"])

    def test_stats(self):
        self.assertEqual(
            mage_stats(self.mages),
            {"max_power": 10, "min_power": 5, "avg_power": 7.5},
        )
        self.assertEqual(
            mage_stats([]), {"max_power": 0, "min_power": 0, "avg_power": 0.0},
        )


if __name__ == "__main__":
    unittest.main()
