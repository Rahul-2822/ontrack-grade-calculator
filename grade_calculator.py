class GradeCalculator:

    def calculate_average(self, scores: list) -> float:
        """Calculate the average of a list of scores."""
        if not scores:
            raise ValueError("Scores list cannot be empty.")
        return sum(scores) / len(scores)

    def get_letter_grade(self, score: float) -> str:
        """Return Deakin-style letter grade for a numeric score."""
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0 and 100.")
        if score >= 80:
            return "HD"
        elif score >= 70:
            return "D"
        elif score >= 60:
            return "C"
        elif score >= 50:
            return "P"
        else:
            return "N"

    def is_passing(self, score: float) -> bool:
        """Return True if the score is 50 or above."""
        return score >= 50

    def get_student_result(self, student_id: str, scores: list) -> dict:
        """Return a full result summary for a student."""
        average = self.calculate_average(scores)
        return {
            "student_id": student_id,
            "average": average,
            "grade": self.get_letter_grade(average),
            "passing": self.is_passing(average)
        }