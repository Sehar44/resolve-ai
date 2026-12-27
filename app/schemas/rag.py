

from pydantic import BaseModel, Field


class EvidenceGrade(BaseModel):

    sufficient: bool = Field(
        description=(
            "True if retrieved documents contains sufficient evidence to answer the question."
        )
    )

    reason: str = Field(
        description=(
            "Brief justification for the decision"
        )
    )

class GroundingGrade(BaseModel):

    grounded: bool = Field(
        description=(
            "True if all factual claims in the answer are supported by the retrieved documents"
        )
    )

    reason: str = Field(
        description="Brief justification for the decision"
    )