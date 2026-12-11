"""Deterministic financial calculations. The LLM calls these; it never does maths itself."""


def _ratio(numerator: float, denominator: float, name: str) -> float:
    if denominator == 0:
        raise ValueError(f"{name}: denominator is zero")
    return numerator / denominator


def net_profit_margin(net_profit: float, revenue: float) -> float:
    """Net profit / revenue, as a fraction (0.12 = 12%)."""
    return _ratio(net_profit, revenue, "net_profit_margin")


def return_on_equity(net_profit: float, total_equity: float) -> float:
    return _ratio(net_profit, total_equity, "return_on_equity")


def debt_to_equity(total_debt: float, total_equity: float) -> float:
    return _ratio(total_debt, total_equity, "debt_to_equity")


def yoy_growth(current: float, previous: float) -> float:
    """Year-on-year change as a fraction of the previous year."""
    return _ratio(current - previous, abs(previous), "yoy_growth")


def cagr(start: float, end: float, years: int) -> float:
    """Compound annual growth rate over `years` periods."""
    if years <= 0:
        raise ValueError("cagr: years must be positive")
    if start <= 0 or end <= 0:
        raise ValueError("cagr: start and end must be positive")
    return (end / start) ** (1 / years) - 1
