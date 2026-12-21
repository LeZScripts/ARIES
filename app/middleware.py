from langchain.agents.middleware import (
    SummarizationMiddleware,
    wrap_tool_call
)

from langchain.messages import ToolMessage
from json import JSONDecodeError
from app.config import llm

from langchain.agents.middleware import wrap_model_call
from app.config import fallback_llm
from groq import RateLimitError

summarization = SummarizationMiddleware(
    model=llm,
    trigger=("messages", 30),
    keep=("messages", 10)
)


@wrap_tool_call
def handle_tool_errors(request, handler):
    try:
        result = handler(request)

        if isinstance(result, ToolMessage) and result.content == []:
            return result.model_copy(
                update={"content": "[]"}
            )

        return result

    except (OSError, JSONDecodeError, UnicodeDecodeError):
        return ToolMessage(
            content="Portfolio data is temporarily unavailable. "
                    "Tell the user and avoid guessing.",
            tool_call_id=request.tool_call["id"],
            status="error"
        )
        
        
@wrap_model_call
def rate_limit_fallback(request, handler):

    try:
        return handler(request)

    except RateLimitError:

        print("Primary model rate limited. Switching model.")

        return handler(
            request.override(model=fallback_llm)
        )