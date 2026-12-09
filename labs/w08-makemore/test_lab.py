import random
import unittest

from bigram import counts, probabilities, sample_name, vocabulary


class W08(unittest.TestCase):
    def test_t1_mapping(self):
        chars, ids = vocabulary(["ba", "aa"])
        self.assertEqual(chars, (".", "a", "b"))
        self.assertEqual(ids, {".":0, "a":1, "b":2})

    def test_t2_counts(self):
        names = ["ab", "aa"]
        ids = {".":0, "a":1, "b":2}
        self.assertEqual(counts(names, ids), [[0,2,0],[1,1,1],[1,0,0]])

    def test_t3_rows(self):
        rows = probabilities([[0,0,0],[2,0,0],[1,5,0]], smoothing=1)
        for row in rows:
            self.assertTrue(all(value >= 0 for value in row))
            self.assertAlmostEqual(sum(row), 1.0)
        self.assertAlmostEqual(rows[0][0], 1/3)
        self.assertAlmostEqual(rows[1][0], 3/5)

    def test_t4_sampling(self):
        rng = random.Random(101)
        self.assertEqual(sample_name([[0,1],[1,0]], (".","a"), rng), ("a",True))
        self.assertEqual(sample_name([[0,1],[0,1]], (".","a"), rng, 4), ("aaaa",False))
        probs = [[0,0.5,0.5],[1,0,0],[1,0,0]]
        chars = (".","a","b")
        r1, r2 = random.Random(101), random.Random(101)
        first = [sample_name(probs,chars,r1) for _ in range(16)]
        self.assertEqual(first, [sample_name(probs,chars,r2) for _ in range(16)])
        self.assertEqual(set(first), {("a", True), ("b", True)})


if __name__ == "__main__":
    unittest.main()
