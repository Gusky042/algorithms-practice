import pytest

from repeats import first_repeat


@pytest.mark.parametrize( "names, expected", [
 (["Emma", "Ebuka", "Chidera", "Chidi", "IJ", "Chidera", "Emma"], "Chidera"),
 (["Emma", "Ebuka", "Chidera", "Chidi", "IJ"], None),
 ([], None),
 (["Emma", "Ebuka", "Chidera", "Chidi", "IJ", "IJ"], "IJ"),
 (["Emma", " ", "Chidera", "Chidi", " ", "IJ", "Emma", "Ebuka"], " ")
])


def test_first_repeat(names, expected):
    assert first_repeat(names) == expected