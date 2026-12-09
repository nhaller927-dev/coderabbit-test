# simple_utils.py - A tiny utility library

from fractions import Fraction
from typing import Union, overload


def reverse_string(text: str) -> str:
    """Return the characters of text in reverse order.

    Raise TypeError if text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError(f"text must be a string, got {type(text).__name__}")
    return text[::-1]


def count_words(sentence: str) -> int:
    """Count whitespace-separated items in sentence.

    Empty and whitespace-only strings have zero items.
    Raise TypeError if sentence is not a string.
    """
    if not isinstance(sentence, str):
        raise TypeError(f"sentence must be a string, got {type(sentence).__name__}")
    return len(sentence.split())


@overload
def celsius_to_fahrenheit(celsius: Union[int, float]) -> float: ...


@overload
def celsius_to_fahrenheit(celsius: Fraction) -> Fraction: ...


def celsius_to_fahrenheit(celsius: Union[int, float, Fraction]) -> Union[float, Fraction]:
    """Convert a Celsius temperature to Fahrenheit.

    Accept int, float, and Fraction values. Booleans are accepted as
    integers: False is 0 and True is 1. Fractions return exact Fraction
    results; integers and floats return floats.
    Raise TypeError for other input types.
    """
    if not isinstance(celsius, (int, float, Fraction)):
        raise TypeError(
            f"celsius must be an int, float, or Fraction, got {type(celsius).__name__}"
        )
    return (celsius * 9 / 5) + 32
