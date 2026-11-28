import unittest

from dispatch import CASES, Job, compare, review


class DispatchTests(unittest.TestCase):
    def test_density_wins_mixed_repairs(self):
        self.assertEqual([review(plan, CASES[0])[0] for plan in compare(CASES[0])], [10, 17, 17])

    def test_single_expensive_repair_can_win(self):
        self.assertEqual([review(plan, CASES[1])[0] for plan in compare(CASES[1])], [11, 6, 11])

    def test_overlong_repair_is_skipped(self):
        chosen = compare(CASES[2])[2]
        self.assertEqual(review(chosen, CASES[2]), (11, 25))

    def test_reviewer_rejects_over_budget(self):
        with self.assertRaisesRegex(ValueError, "available time"):
            review(CASES[0].jobs, CASES[0])

    def test_reviewer_rejects_duplicates_and_unknown_jobs(self):
        job = CASES[0].jobs[0]
        for plan in ((job, job), (Job("unknown", 1, 99),)):
            with self.subTest(plan=plan), self.assertRaisesRegex(ValueError, "duplicate or unknown"):
                review(plan, CASES[0])


if __name__ == "__main__":
    unittest.main()
