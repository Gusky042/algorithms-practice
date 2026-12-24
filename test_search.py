import pytest
from search import binary_search

ITEMS = [3, 8, 15, 20, 31, 42, 57]

@pytest.mark.parametrize( "target, expected", [
    (31, 4),     # in the middle area
    (3, 0),      # the very first item
    (57, 6),     # the very last item
    (10, None),     # missing, between two items
    (1, None),      # missing, smaller than everything
    (100, None),    # missing, bigger than everything
]
)

def test_binary_search(target, expected):
    assert binary_search(ITEMS, target) == expected

def test_binary_search_empty_list():
    assert binary_search([], 5) is None