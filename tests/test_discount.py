import pytest

from app.discount import final_price


@pytest.mark.parametrize("amount", [1000, 4999])
def test_no_discount(amount: int) -> None:
    assert final_price(amount) == amount


def test_border() -> None:
    assert final_price(5000) == 4750


def test_round_down() -> None:
    assert final_price(5001) == 4750


@pytest.mark.parametrize("amount", [0, -1])
def test_nonpositive_amount(amount: int) -> None:
    with pytest.raises(ValueError):
        final_price(amount)
