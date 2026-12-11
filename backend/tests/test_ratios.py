import pytest

from app.tools import ratios


def test_net_profit_margin():
    assert ratios.net_profit_margin(20, 200) == pytest.approx(0.10)


def test_return_on_equity():
    assert ratios.return_on_equity(30, 300) == pytest.approx(0.10)


def test_debt_to_equity():
    assert ratios.debt_to_equity(150, 100) == pytest.approx(1.5)


def test_yoy_growth():
    assert ratios.yoy_growth(110, 100) == pytest.approx(0.10)
    assert ratios.yoy_growth(-50, -100) == pytest.approx(0.5)


def test_cagr():
    assert ratios.cagr(100, 121, 2) == pytest.approx(0.10)


@pytest.mark.parametrize(
    "call",
    [
        lambda: ratios.net_profit_margin(1, 0),
        lambda: ratios.cagr(100, 200, 0),
        lambda: ratios.cagr(-1, 200, 3),
    ],
)
def test_invalid_inputs_raise(call):
    with pytest.raises(ValueError):
        call()
