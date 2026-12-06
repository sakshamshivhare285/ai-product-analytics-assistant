import pytest

from app.services.conversion import calculate_conversion


# 1. Valid conversion scenarios
@pytest.mark.parametrize(
    "subscribers, visitors, expected",
    [
        (1500, 10000, 15.0),
        (500, 10000, 5.0),
        (2500, 10000, 25.0),
        (0, 10000, 0.0),
        (10000, 10000, 100.0),
        (1, 100, 1.0),
    ],
)
def test_calculate_conversion_returns_percentage(subscribers, visitors, expected):
    result = calculate_conversion(subscribers, visitors)

    assert result == pytest.approx(expected)


# 2. Invalid data types
@pytest.mark.parametrize(
    "subscribers, visitors",
    [
        (1500.5, 10000),
        (1500, 10000.5),
        ("1500", 10000),
        (1500, "10000"),
    ],
)
def test_calculate_conversion_rejects_non_integer_inputs(subscribers, visitors):
    with pytest.raises(TypeError):
        calculate_conversion(subscribers, visitors)


# 3. Negative values
@pytest.mark.parametrize(
    "subscribers, visitors",
    [
        (-100, 10000),
        (100, -10000),
        (-100, -10000),
    ],
)
def test_calculate_conversion_rejects_negative_values(subscribers, visitors):
    with pytest.raises(ValueError):
        calculate_conversion(subscribers, visitors)


# 4. Zero visitors
def test_calculate_conversion_rejects_zero_visitors():
    with pytest.raises(ValueError, match="Visitors cannot be zero"):
        calculate_conversion(1500, 0)


# 5. Subscribers cannot exceed visitors
def test_calculate_conversion_rejects_subscribers_exceeding_visitors():
    with pytest.raises(
        ValueError,
        match="Subscribers cannot exceed visitors",
    ):
        calculate_conversion(12000, 10000)


# 6. approximate floating point results


def test_calculate_conversion_handles_decimal_precision():
    result = calculate_conversion(1, 3)

    assert result == pytest.approx(33.333333333333336)
