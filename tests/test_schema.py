import pytest
from pydantic import ValidationError

from app.api.schemas import ConversionRequest


def test_conversion_request_accepts_valid_integers():
    request = ConversionRequest(
        subscribers=1500,
        visitors=10000,
    )

    assert request.subscribers == 1500
    assert request.visitors == 10000


def test_conversion_request_rejects_string_subscribers():
    with pytest.raises(ValidationError):
        ConversionRequest(
            subscribers="1500",
            visitors=10000,
        )


def test_conversion_request_rejects_string_visitors():
    with pytest.raises(ValidationError):
        ConversionRequest(
            subscribers=1500,
            visitors="10000",
        )
