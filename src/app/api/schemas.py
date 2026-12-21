from pydantic import BaseModel, ConfigDict


class ConversionRequest(BaseModel):
    model_config = ConfigDict(strict=True)

    subscribers: int
    visitors: int


class ConversionResponse(BaseModel):
    metric: str
    value: float
    unit: str
