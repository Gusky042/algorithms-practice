import pytest
from sorting import selection_sort

@pytest.mark.parametrize("items", [
    [42, 8, 57, 3, 20],
    [5, 2, 9, 1],
    [1, 2, 3, 4],        # already sorted
    [4, 3, 2, 1],        # backwards
    [3, 1, 3, 2],        # with a repeat
    [],                  # empty
    [7],                 # one item
])
def test_selection_sort(items):
    assert selection_sort(items) == sorted(items)