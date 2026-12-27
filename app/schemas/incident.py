

from typing import Literal

from pydantic import BaseModel, Field


class IncidentClassification(BaseModel):
    employee_id: str | None = Field(
        default=None,
        description="The employee ID associated with the incident."
    )
    category: Literal[
        "network",
        "identity",
        "access_management",
        "application",
        "device",
        "unknown"
    ] = Field(description="Primary category of the incident.")

    severity: Literal[
        "low",
        "medium",
        "high",
        "critical"
    ] = Field(description="Severity lbased on business impact.")

    summary: str = Field(
        description="Concise summary of the reported issue."
    )

    affected_services: str | None = Field(
        default=None,
        description="Affected service, if identifiable."
    )

    symptoms: list[str] = Field(
        default_factory=list,
        description="Symptoms explicitly reported by the user."  
    )

    troubleshooting_attempted: list[str] = Field(
        default_factory=list,
        description="Troubleshooting steps already attempted."
    )

    missing_information: list[str] = Field(
        default_factory=list,
        description="Information needed for further investigation."
    )

    requires_clarification: bool = Field(
        description="Whether essential information is missing."
    )