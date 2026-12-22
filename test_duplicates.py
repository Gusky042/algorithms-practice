import pytest
from duplicates import has_duplicate, has_duplicate_fast

CASES = [
    (["2026-12-20", "2026-12-21", "2026-12-20"], True),
    ([None], False),
    ([], False),
    (["2026-12-20"], False),
    (["2026-12-20", "2026-12-21", "2026-12-22"], False),
    (["2026-12-20", "2026-12-20"], True),                       
    (["2026-12-21", "2026-12-22", "2026-12-23", "2026-12-21"], True),   
]

@pytest.mark.parametrize("dates, expected", CASES)
def test_has_duplicate(dates, expected):
    assert has_duplicate(dates) == expected

@pytest.mark.parametrize("dates, expected", CASES)
def test_has_duplicate_fast(dates, expected):
    assert has_duplicate_fast(dates) == expected