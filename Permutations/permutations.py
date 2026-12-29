def permutations(array):
    """All orderings of the elements, in the order of the example in Description.txt."""
    if len(array) <= 1:
        return [list(array)]
    result = []
    for i, first in enumerate(array):
        for rest in permutations(array[:i] + array[i + 1:]):
            result.append([first] + rest)
    return result
