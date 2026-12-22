import pytest
from tally import count_all, busiest_date

@pytest.mark.parametrize("dates, expected", [
    (["20", "21", "20"], {"20": 2, "21": 1}),
    ([], {}),
    (["20", "20", "20", "20"], {"20": 4}),
    (["20", "21", "20", "23"], {"20": 2, "21": 1, "23": 1}),
])
def test_count_all(dates, expected):
    assert count_all(dates) == expected


@pytest.mark.parametrize("counts, expected", [
    ({"20": 2, "21": 1, "22": 3}, "22"),
    ({},  None),
    ({"20": 5}, "20"),
    ({"20": 2, "21": 2}, "20"),
])

def test_busiest_date(counts, expected):
    assert  busiest_date(counts) == expected