import itertools
import random
import unittest

from affine_cone import fuse


def simulate(gates, value):
    for kind, *qs in gates:
        if all((value >> q) & 1 for q in qs[:-1]):
            value ^= 1 << qs[-1]
    return value


class FusionTests(unittest.TestCase):
    def assert_identity(self, before, n):
        replacement = fuse(before[0], before[1:-1], before[-1])
        self.assertIsNotNone(replacement)
        self.assertLess(sum(g[0] == "CCX" for g in replacement), 2)
        for value in range(1 << n):
            self.assertEqual(simulate(before, value), simulate(replacement, value))

    def test_control_negation_cancels_both_ccx(self):
        self.assert_identity([("CCX", 0, 1, 3), ("X", 0), ("CCX", 0, 1, 3)], 4)

    def test_changed_control_combines_two_products(self):
        self.assert_identity([("CCX", 0, 1, 3), ("CX", 2, 0), ("CCX", 0, 1, 3)], 4)

    def test_majority_with_overlap(self):
        self.assert_identity([("CCX", 0, 1, 3), ("CX", 1, 0), ("CCX", 0, 2, 3)], 4)

    def test_target_read_is_barrier(self):
        self.assertIsNone(fuse(("CCX", 0, 1, 3), [("CX", 3, 4)], ("CCX", 0, 2, 3)))

    def test_rank_four_not_claimed_as_one(self):
        self.assertIsNone(fuse(("CCX", 0, 1, 4), [], ("CCX", 2, 3, 4)))

    def test_random_affine_cones_against_full_truth_tables(self):
        rng = random.Random(20261218)
        eligible = 0
        for _ in range(500):
            controls = list(range(5))
            a, b = rng.sample(controls, 2)
            c, d = rng.sample(controls, 2)
            middle = []
            for _ in range(rng.randrange(8)):
                x, y = rng.sample(controls, 2)
                middle.append(("CX", x, y) if rng.random() < 0.8 else ("X", x))
            before = [("CCX", a, b, 5), *middle, ("CCX", c, d, 5)]
            if fuse(before[0], middle, before[-1]) is not None:
                self.assert_identity(before, 6)
                eligible += 1
        self.assertGreater(eligible, 50)


if __name__ == "__main__":
    unittest.main()
