from fastapi import APIRouter, HTTPException

from app.api.schemas import ConversionRequest, ConversionResponse
from app.services.conversion import calculate_conversion

router = APIRouter()


@router.get("/")
def root():
    return {"message": "AI Product Analytics Assistant is running"}


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "AI Product Analytics Assistant",
    }


@router.post(
    "/conversion",
    response_model=ConversionResponse,
)
def calculate_conversion_endpoint(request: ConversionRequest):
    try:
        result = calculate_conversion(
            subscribers=request.subscribers,
            visitors=request.visitors,
        )

        return {
            "metric": "conversion_rate",
            "value": result,
            "unit": "percent",
        }

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error
