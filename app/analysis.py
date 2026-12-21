from langchain.messages import HumanMessage, ToolMessage
from pydantic import TypeAdapter, ValidationError
from app.schemas.response import Evidence


adapter = TypeAdapter(Evidence)


def get_evidence(messages):

    evidence = {}

    for message in reversed(messages):

        if isinstance(message, HumanMessage):
            break

        if (
            isinstance(message, ToolMessage)
            and message.name == "compare_skills"
            and message.status == "success"
        ):
            try:
                data = adapter.validate_json(message.text)

                evidence = {**data, **evidence}

            except ValidationError:
                continue

    return evidence or None