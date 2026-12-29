import random

from load import load

bst = load("Binary Search Tree", "bst")


def tree(values):
    result = bst.BinarySearchTree()
    result.fromArray(values)
    return result


def test_empty_tree():
    empty = bst.BinarySearchTree()
    assert empty.visitedNodes() == 0
    assert empty.search(1) is False
    assert empty.min() is None and empty.max() is None
    assert empty.visitedNodes() == 0


def test_repeated_value_is_kept_once():
    t = tree([5, 3, 5, 3])
    assert t.search(5) and t.search(3)
    assert t.min() == 3 and t.visitedNodes() == 2


def test_large_numbers_are_found():
    assert tree([int("100000"), int("7")]).search(int("100000"))


def test_depth_of_the_found_node():
    t = tree([5, 3, 8, 1])
    assert t.search(5) and t.visitedNodes() == 1
    assert t.search(1) and t.visitedNodes() == 3
    assert not t.search(9) and t.visitedNodes() == 2


def test_against_a_set():
    for _ in range(200):
        values = [random.randint(-1000, 1000) for _ in range(random.randint(1, 60))]
        t = tree(values)
        assert (t.min(), t.max()) == (min(values), max(values))
        for probe in values + [random.randint(-1000, 1000) for _ in range(10)]:
            assert t.search(probe) == (probe in values)
