from app.agent import agent
from app.analysis import get_evidence
from app.suggestions import generate_suggestions

from langchain.messages import AIMessageChunk
from groq import GroqError, RateLimitError


def stream_answer(question: str, thread_id: str):

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    try:
        messages = []

        for mode, data in agent.stream(
            {"messages": [("user", question)]},
            config=config,
            stream_mode=["messages", "values"]
        ):

            if mode == "values":
                messages = data["messages"]
                continue

            chunk, metadata = data

            if metadata.get("langgraph_node") != "model":
                continue

            if isinstance(chunk, AIMessageChunk) and chunk.text:
                yield {
                    "type": "text",
                    "text": chunk.text
                }

        answer = messages[-1].text.strip() if messages else ""

        if not answer:
            yield {
                "type": "error",
                "status": 502
            }
            return

        yield {
            "type": "recruiter_analysis",
            "data": get_evidence(messages)
        }

        yield {
            "type": "suggestions",
            "data": generate_suggestions(question, answer, thread_id)
        }

        yield {"type": "done"}

    except RateLimitError as exc:
        yield {
            "type": "error",
            "status": 429,
            "retry_after": exc.response.headers.get("retry-after")
        }

    except GroqError:
        yield {"type": "error", "status": 502}
