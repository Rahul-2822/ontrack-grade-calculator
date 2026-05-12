import pytest
from grade_calculator import GradeCalculator

class TestGradeCalculator:

    def setup_method(self):
        self.calc = GradeCalculator()

    # --- calculate_average tests ---
    def test_calculate_average_normal(self):
        assert self.calc.calculate_average([80, 90, 70]) == 80.0

    def test_calculate_average_single_score(self):
        assert self.calc.calculate_average([100]) == 100.0

    def test_calculate_average_empty_raises(self):
        with pytest.raises(ValueError):
            self.calc.calculate_average([])

    # --- get_letter_grade tests ---
    def test_grade_hd(self):
        assert self.calc.get_letter_grade(85) == "HD"

    def test_grade_d(self):
        assert self.calc.get_letter_grade(75) == "D"

    def test_grade_c(self):
        assert self.calc.get_letter_grade(65) == "C"

    def test_grade_p(self):
        assert self.calc.get_letter_grade(55) == "P"

    def test_grade_n(self):
        assert self.calc.get_letter_grade(40) == "N"

    def test_grade_boundary_invalid(self):
        with pytest.raises(ValueError):
            self.calc.get_letter_grade(110)

    # --- is_passing tests ---
    def test_is_passing_true(self):
        assert self.calc.is_passing(50) == True

    def test_is_passing_false(self):
        assert self.calc.is_passing(49) == False

    # --- get_student_result tests ---
    def test_full_student_result(self):
        result = self.calc.get_student_result("S001", [80, 90, 70])
        assert result["student_id"] == "S001"
        assert result["average"] == 80.0
        assert result["grade"] == "HD"
        assert result["passing"] == True