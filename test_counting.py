import pytest
from counting import count_date

@pytest.mark.parametrize("dates, date_asked, expected", [
    (["2026-12-20", "2026-12-21", "2026-12-20"], "2026-12-20", 2),
    ([], "2026-12-20", 0),
    (["2026-12-23", "2026-12-21", "2026-12-25"], "2026-12-20", 0),
    (["2026-12-20", "", "2026-12-21", "2026-12-20"], "2026-12-20",  2),
])

def test_counting(dates, date_asked, expected):
    assert count_date(dates, date_asked) == expected
