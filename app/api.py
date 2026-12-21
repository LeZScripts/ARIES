from fastapi import FastAPI, HTTPException, Request, Response
from langchain.messages import HumanMessage
from groq import GroqError, RateLimitError
from uuid import uuid4

from app.agent import agent
from app.memory import memory
from app.schemas.request import ChatRequest
from app.schemas.response import AriesResponse
from app.suggestions import generate_suggestions
from app.analysis import get_evidence

import json

from fastapi.responses import StreamingResponse
from app.streaming import stream_answer

app = FastAPI(
    title="ARIES",
    description="Personal AI Portfolio Assistant",
    version="1.0.0"
)
sessions = {}


@app.get("/")
def home():
    return {"message": "Welcome to ARIES"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/chat", response_model=AriesResponse)
def chat(
    request: ChatRequest,
    http: Request,
    outgoing: Response
):

    sid = http.cookies.get("aries_session")

    if sid not in sessions:
        sid = str(uuid4())

        sessions[sid] = str(uuid4())

        outgoing.set_cookie(
            key="aries_session",
            value=sid,
            httponly=True,
            samesite="lax"
        )

    thread_id = sessions[sid]

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    try:
        response = agent.invoke(
            {
                "messages": [
                    HumanMessage(content=request.message)
                ]
            },
            config=config
        )

        messages = response["messages"]

        answer = messages[-1].text.strip()

        if not answer:
            raise HTTPException(
                status_code=502,
                detail="ARIES returned an empty answer."
            )

        return AriesResponse(
            answer=answer,
            suggested_questions=generate_suggestions(
                request.message,
                answer,
                thread_id
            ),
            recruiter_analysis=get_evidence(messages)
        )

    except RateLimitError as exc:

        wait = exc.response.headers.get("retry-after")

        raise HTTPException(
            status_code=429,
            detail=(
                f"Rate limit reached. Retry in {wait} seconds."
                if wait
                else "Rate limit reached. Try again later."
            ),
            headers={"Retry-After": wait} if wait else None
        ) from exc
    


@app.post(
    "/chat/stream",
    response_class=StreamingResponse,
    responses={
        200: {
            "description": "Streaming NDJSON response",
            "content": {
                "application/x-ndjson": {
                    "schema": {"type": "string"}
                }
            }
        }
    }
)
def chat_stream(request: ChatRequest, http: Request):

    sid = http.cookies.get("aries_session")

    if sid not in sessions:
        sid = str(uuid4())
        sessions[sid] = str(uuid4())

    thread_id = sessions[sid]

    def events():
        for event in stream_answer(
            request.message,
            thread_id
        ):
            yield json.dumps(event) + "\n"

    response = StreamingResponse(
        events(),
        media_type="application/x-ndjson",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no"
        }
    )

    response.set_cookie(
        key="aries_session",
        value=sid,
        httponly=True,
        samesite="lax"
    )

    return response