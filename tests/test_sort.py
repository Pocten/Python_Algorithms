import random

import pytest

from load import load

sort = load("Data Sorting", "sort")


def test_examples_from_the_task():
    assert sort.sortNumbers([4, 2, 3], "ASC") == [2, 3, 4]
    assert sort.sortNumbers([4, 2, 3], "DESC") == [4, 3, 2]
    assert sort.sortData([2, 5, 6], ["Ford", "BMW", "Audi"], "ASC") == ["Ford", "BMW", "Audi"]
    assert sort.sortData([3, 2, 4], ["Ford", "BMW", "Audi"], "DESC") == ["Audi", "Ford", "BMW"]


def test_against_sorted():
    for _ in range(200):
        numbers = [random.uniform(-100, 100) for _ in range(random.randint(0, 40))]
        assert sort.sortNumbers(numbers[:], "ASC") == sorted(numbers)
        assert sort.sortNumbers(numbers[:], "DESC") == sorted(numbers, reverse=True)


def test_lists_of_different_length():
    with pytest.raises(ValueError):
        sort.sortData([1], ["a", "b"], "ASC")
