from pydantic import BaseModel


class ClaimResponse(BaseModel):
    extractedFields: dict
    missingFields: list
    recommendedRoute: str
    reasoning: str
