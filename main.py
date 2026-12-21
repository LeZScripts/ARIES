from app.agent import agent
from app.schemas.response import AriesResponse
from langchain.messages import HumanMessage
from groq import BadRequestError, RateLimitError
from app.suggestions import generate_suggestions
from app.analysis import get_evidence

config = {
    "configurable": {
        "thread_id": "user_1"
    }
}


while True:
    question = input("\nYou: ").strip()

    if question.lower() == "exit":
        print("ARIES: Goodbye!")
        break

    if not question:
        continue

    try:
        response = agent.invoke(
            {
                "messages": [
                    HumanMessage(content=question)
                ]
            },
            config=config
        )

    except RateLimitError:
        print("ARIES: I'm temporarily rate limited. Please try again shortly.")
        continue
    
    except BadRequestError:
        print("ARIES: Could you rephrase your question?")
        continue

    answer = response["messages"][-1].text

    print("\nARIES:", answer, flush=True)

    suggestions = generate_suggestions(
        question,
        answer,
        config["configurable"]["thread_id"]
    )

    result = AriesResponse(
            answer=answer,
            suggested_questions=suggestions,
            recruiter_analysis=get_evidence(
                response["messages"]
            )
        )


    if result.suggested_questions:
        print("\nYou might also ask:")

        for suggestion in result.suggested_questions[:2]:
            print("-", suggestion)