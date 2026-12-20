"""Exhaustive small-CNF controls for the SAT scaling prototype."""
import itertools
import unittest

from dw_rne_sat_scale_001 import solve, verify

CLAUSES = [
    (1,), (-1,), (2,), (-2,),
    (1, 2), (1, -2), (-1, 2), (-1, -2),
]

def brute_force(cnf, n=2):
    for values in itertools.product((False, True), repeat=n):
        assignment = {i + 1: values[i] for i in range(n)}
        if all(any(assignment[abs(lit)] == (lit > 0) for lit in clause)
               for clause in cnf):
            return assignment
    return None

class ExhaustiveTwoVariableTests(unittest.TestCase):
    def test_all_formula_subsets_up_to_four_clauses(self):
        tested = 0
        for size in range(5):
            for cnf in itertools.combinations(CLAUSES, size):
                expected = brute_force(cnf)
                for retained in (False, True):
                    actual, _stats = solve(cnf, retained=retained)
                    self.assertEqual(actual is None, expected is None,
                                     msg=f"CNF={cnf}, retained={retained}")
                    if actual is not None:
                        self.assertTrue(verify(cnf, actual),
                                        msg=f"Invalid witness for {cnf}")
                tested += 1
        self.assertEqual(tested, 163)

if __name__ == "__main__":
    unittest.main()
