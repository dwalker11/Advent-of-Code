import unittest

import solution

class TestSolution(unittest.TestCase):
    def test_process_update(self):
        p = "75,47,61,53,29"
        self.assertEqual(solution.process_page_update(p), True)

        p = "75,29,13"
        self.assertEqual(solution.process_page_update(p), True)

        p = "75,97,47,61,53"
        self.assertEqual(solution.process_page_update(p), False)

if __name__ == "__main__":
    unittest.main()
