"""CSC 1001 - Programming Assignment 1: student-written unit tests.

Create at least TWO separate, meaningful unit tests for each function.
The sixteen methods below are ONLY PLACEHOLDERS: they are not real tests.

Replace each self.fail(...) with test inputs, a call to the appropriate
hw1 function, and unittest assertions about its expected output.
Use methods like self.assertEqual(...) or self.assertAlmostEqual(...).

IMPORTANT: The initial test failures are intentional until you write tests
and implement the functions in hw1.py. Do not simply delete the tests.
"""

import unittest

import data
import hw1


class TestHomework1(unittest.TestCase):

    # Part 1: vowel_count
    def test_vowel_count_case_insensitive(self):
        # TODO: Arrange inputs, call hw1.vowel_count, and assert the result.
        self.assertEqual(hw1.vowel_count("Apple AEIOU"), 7)

    def test_vowel_count_empty_string(self):
        # TODO: Arrange inputs, call hw1.vowel_count, and assert the result.
        self.assertEqual(hw1.vowel_count(""), 0)
        

    # Part 2: short_lists
    def test_short_lists_mixed_lengths(self):
        # TODO: Arrange inputs, call hw1.short_lists, and assert the result.
        self.assertEqual(hw1.short_lists([[1], [2, 3], [], [4, 5, 6], [7, 8]]), [[2, 3], [7, 8]])

    def test_short_lists_no_matching_lengths(self):
        # TODO: Arrange inputs, call hw1.short_lists, and assert the result.
        self.assertEqual(hw1.short_lists([[], [1], [2, 3, 4]]), [])

    # Part 3: ascending_pairs
    def test_ascending_pairs_reversed_pairs(self):
        # TODO: Arrange inputs, call hw1.ascending_pairs, and assert the result.
        self.assertEqual(hw1.ascending_pairs([[9, 2], [5, 5], [1, 3]]),[[2, 9], [5, 5], [1, 3]])

    def test_ascending_pairs_other_lengths_unchanged(self):
        # TODO: Arrange inputs, call hw1.ascending_pairs, and assert the result.
        self.assertEqual(hw1.ascending_pairs([[], [3], [3, 1, 2], [8 , -1]]), [[], [3], [3, 1, 2], [-1, 8]])

    # Part 4: add_prices
    def test_add_prices_no_cents_carry(self):
        # TODO: Arrange inputs, call hw1.add_prices, and assert the result.
        self.assertEqual(hw1.add_prices(data.Price(1, 20), data.Price(2, 30)), data.Price(3, 50))

    def test_add_prices_with_cents_carry(self):
        # TODO: Arrange inputs, call hw1.add_prices, and assert the result.
        self.assertEqual(hw1.add_prices(data.Price(1, 70), data.Price(2, 30)), data.Price(4, 00))

    # Part 5: rectangle_area
    def test_rectangle_area_standard_rectangle(self):
        # TODO: Arrange inputs, call hw1.rectangle_area, and assert the result.
        self.assertEqual(hw1.rectangle_area(data.Rectangle(data.Point(1, 5), data.Point(4, 1))), 12)

    def test_rectangle_area_negative_coordinates(self):
        # TODO: Arrange inputs, call hw1.rectangle_area, and assert the result.
        self.assertEqual(hw1.rectangle_area(data.Rectangle(data.Point(-5, -1), data.Point(-1, -4))), 12)

    # Part 6: books_by_author
    def test_books_by_author_matching_authors(self):
        # TODO: Arrange inputs, call hw1.books_by_author, and assert the result.
        first = data.Book(["A", "B"], "First")
        second = data.Book(["B"], "Second")
        third = data.Book(["C"], "Third")
        self.assertEqual(hw1.books_by_author("B", [first, second, third]), [first, second])

    def test_books_by_author_no_matches(self):
        # TODO: Arrange inputs, call hw1.books_by_author, and assert the result.
            book = data.Book(["A"], "First")
            self.assertEqual(hw1.books_by_author("B", [book]), [])
            self.assertEqual(hw1.books_by_author("A", []), [])

    # Part 7: circle_bound
    def test_circle_bound_square(self):
        rectangle = data.Rectangle(data.Point(0, 4), data.Point(4, 0))
        circle = hw1.circle_bound(rectangle)
        self.assertEqual((circle.center.x, circle.center.y), (2, 2))

    def test_circle_bound_non_square_rectangle(self):
        rectangle = data.Rectangle(data.Point(-4, 7), data.Point(4, 1))
        circle = hw1.circle_bound(rectangle)
        self.assertEqual(circle.radius, 5)

    # Part 8: below_pay_average
    def test_below_pay_average_different_pay_rates(self):
        employees = [data.Employee("Low", 10), data.Employee("Average", 20), data.Employee("High", 30)]
        self.assertEqual(hw1.below_pay_average(employees), ["Low"])

    def test_below_pay_average_empty_list(self):
        self.assertEqual(hw1.below_pay_average([]), [])
        employees = [data.Employee("A", 20), data.Employee("B", 20)]
        self.assertEqual(hw1.below_pay_average(employees), [])


if __name__ == '__main__':
    unittest.main()
