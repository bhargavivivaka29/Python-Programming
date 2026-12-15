
import unittest
from student_marks_analyzer import calculate_grade


class TestGradeCalculation(unittest.TestCase):

    def test_a_plus_grade(self):
        self.assertEqual(calculate_grade(95), "A+")

    def test_a_grade(self):
        self.assertEqual(calculate_grade(85), "A")

    def test_b_grade(self):
        self.assertEqual(calculate_grade(75), "B")

    def test_c_grade(self):
        self.assertEqual(calculate_grade(65), "C")

    def test_d_grade(self):
        self.assertEqual(calculate_grade(55), "D")

    def test_needs_improvement(self):
        self.assertEqual(
            calculate_grade(40),
            "Needs Improvement"
        )


if __name__ == "__main__":
    unittest.main()
