import unittest
from decimal import Decimal
from fractions import Fraction
from typing import Union, get_type_hints

from simple_utils import celsius_to_fahrenheit, count_words, reverse_string


class SimpleUtilsTests(unittest.TestCase):
    def test_temperature_type_hints(self):
        self.assertEqual(
            get_type_hints(celsius_to_fahrenheit),
            {"celsius": Union[int, float, Fraction], "return": Union[float, Fraction]},
        )

    def test_reverse_string(self):
        self.assertEqual(reverse_string("a b!"), "!b a")
        self.assertEqual(reverse_string(""), "")

    def test_count_words(self):
        for sentence, expected in (
            ("", 0),
            (" \t\n", 0),
            ("  one\ttwo\nthree\u2003four  ", 4),
            ("hello,world!", 1),
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(count_words(sentence), expected)

    def test_string_functions_reject_non_strings(self):
        for func, parameter in (
            (reverse_string, "text"),
            (count_words, "sentence"),
        ):
            for value in (b"words", ["words"], None):
                with self.subTest(function=func.__name__, value=value):
                    with self.assertRaisesRegex(
                        TypeError,
                        rf"{parameter} must be a string, got {type(value).__name__}",
                    ):
                        func(value)

    def test_temperature_conversion(self):
        for celsius, expected in ((0, 32.0), (100, 212.0), (-40, -40.0), (12.5, 54.5)):
            with self.subTest(celsius=celsius):
                result = celsius_to_fahrenheit(celsius)
                self.assertIsInstance(result, float)
                self.assertEqual(result, expected)

    def test_fraction_and_boolean_temperatures(self):
        result = celsius_to_fahrenheit(Fraction(1, 3))
        self.assertIsInstance(result, Fraction)
        self.assertEqual(result, Fraction(163, 5))
        self.assertEqual(celsius_to_fahrenheit(False), 32.0)
        self.assertEqual(celsius_to_fahrenheit(True), 33.8)

    def test_temperature_rejects_unsupported_types(self):
        for value in ("10", None, Decimal("10"), 1 + 2j):
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                    TypeError,
                    rf"celsius must be an int, float, or Fraction, got {type(value).__name__}",
                ):
                    celsius_to_fahrenheit(value)
