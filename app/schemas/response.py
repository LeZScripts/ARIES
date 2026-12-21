from pydantic import BaseModel, Field
from typing import Literal


Evidence = dict[
    str,
    list[str] | Literal[
        "Listed in skills",
        "Needs verification"
    ]
]


class AriesResponse(BaseModel):

    answer: str = Field(min_length=1)

    suggested_questions: list[str] = Field(
        max_length=3
    )

    recruiter_analysis: Evidence | None = None