from app.streaming import stream_answer


def print_reply(question: str) -> None:
    print("\nARIES: ", end="", flush=True)
    for event in stream_answer(question, thread_id="user_1"):
        if event["type"] == "text":
            print(event["text"], end="", flush=True)
        elif event["type"] == "recruiter_analysis":
            # The answer is complete. Finish the line before suggestions load.
            print(flush=True)
        elif event["type"] == "suggestions" and event["data"]:
            print("\nYou might also ask:")
            for suggestion in event["data"][:2]:
                print("-", suggestion)
        elif event["type"] == "error":
            if event["status"] == 429:
                print("\nI'm temporarily rate limited. Please try again shortly.")
            else:
                print("\nI couldn't complete that answer. Please try rephrasing.")
            return


def main() -> None:
    while True:
        question = input("\nYou: ").strip()
        if question.lower() == "exit":
            print("ARIES: Goodbye!")
            break
        if question:
            print_reply(question)


if __name__ == "__main__":
    main()
