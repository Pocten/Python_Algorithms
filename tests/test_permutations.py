from itertools import permutations as reference

from load import load

module = load("Permutations", "permutations")


def test_order_of_the_example_in_the_task():
    assert module.permutations([1, 2, 3]) == [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]


def test_against_itertools():
    for n in range(7):
        items = list(range(n))
        assert module.permutations(items) == [list(p) for p in reference(items)]
        assert items == list(range(n)), "the input is left as it was"
