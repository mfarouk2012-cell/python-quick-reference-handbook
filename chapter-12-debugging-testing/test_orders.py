import pytest
from shop_cost import total

@pytest.mark.parametrize(
    "units, expected",
    [(0, 0), (1, 4), (3, 12)],
)
def test_total(units, expected):
    assert total(units) == expected

def test_negative():
    with pytest.raises(ValueError):
        total(-1)
