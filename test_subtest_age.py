import unittest
from age import categorize_by_age

class TestAgeSubtest(unittest.TestCase):

    # 🔹 Child: 0–9
    def test_child_age(self):
        for age in range(0, 10):
            with self.subTest(age=age):
                result = categorize_by_age(age)
                print(f"{age} is considered as a child.")
                self.assertEqual(result, "Child")

    # 🔹 Adult: 19–65
    def test_adult_age(self):
        for age in range(19, 66):
            with self.subTest(age=age):
                result = categorize_by_age(age)
                print(f"{age} is considered as an adult.")
                self.assertEqual(result, "Adult")

    # 🔹 Golden age: 66+
    def test_golden_age(self):
        for age in range(66, 71):  # เอาแค่บางช่วงพอ
            with self.subTest(age=age):
                result = categorize_by_age(age)
                print(f"{age} is considered as golden age.")
                self.assertEqual(result, "Golden age")


if __name__ == "__main__":
    unittest.main(verbosity=2)