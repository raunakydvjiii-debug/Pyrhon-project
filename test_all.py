"""Automated tests for the corrected E3-E7 examples. Run: python -m unittest -v"""

import unittest
from analyzer import analyze_student
from exp4_strings import clean_name, make_username, valid_roll, search_names
from exp5_loop_control import find_student, present_average, handle_choice
from exp6_membership_enumerate_zip import duplicate_roll, missing_rolls
from exp7_collections import clean_records, organise, flag_sets


class TestCorrectedExamples(unittest.TestCase):
    def test_analyzer_normal_and_empty(self):
        self.assertEqual(analyze_student({"Maths": 80, "Physics": 60})[:3], (140, 70.0, "B"))
        self.assertEqual(analyze_student({})[:3], (0, 0.0, "Needs Improvement"))

    def test_analyzer_rejects_invalid_marks(self):
        with self.assertRaises(ValueError):
            analyze_student({"Maths": 101})

    def test_string_functions(self):
        self.assertEqual(clean_name("  aSHa   verma "), "Asha Verma")
        self.assertEqual(make_username("Kabir Singh"), "ksingh")
        self.assertTrue(valid_roll("A123"))
        self.assertFalse(valid_roll("123A"))
        self.assertEqual(search_names("ME", ["Meera", "Arjun"]), ["Meera"])
        self.assertEqual(search_names("", ["Meera"]), [])

    def test_loop_functions(self):
        students = [{"roll": "A1", "name": "Asha", "marks": {"Maths": 80}},
                    {"roll": "A2", "name": "Ravi", "marks": {"Maths": -1}}]
        self.assertEqual(find_student(students, "a1"), students[0])
        self.assertIsNone(find_student(students, "A9"))
        self.assertEqual(present_average(students, "Maths"), 80.0)
        self.assertIsNone(present_average(students, "Physics"))
        self.assertIn("not implemented", handle_choice("edit"))

    def test_membership(self):
        self.assertTrue(duplicate_roll(["A1"], "a1"))
        self.assertEqual(missing_rolls(["A1", "A2"], ["A1"]), ["A2"])

    def test_collection_processing(self):
        clean = clean_records([
            {"name": " meera sharma ", "marks": [88, 92], "attendance": 90},
            {"name": "arjun singh", "marks": [72, 35], "attendance": 60},
        ])
        by_subject, by_grade = organise(clean)
        self.assertEqual(by_subject["Maths"], [88, 72])
        self.assertTrue(by_grade)
        everyone, weak, low_attendance = flag_sets(clean)
        self.assertEqual(everyone, {"Meera Sharma", "Arjun Singh"})
        self.assertEqual(weak, {"Arjun Singh"})
        self.assertEqual(low_attendance, {"Arjun Singh"})


if __name__ == "__main__":
    unittest.main()
