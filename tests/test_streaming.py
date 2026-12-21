from app.streaming import stream_answer


question = "Who is Lekhit?"

print("ARIES: ", end="", flush=True)

for event in stream_answer(question, "stream_test"):

    if event["type"] == "text":
        print(event["text"], end="", flush=True)

    elif event["type"] == "error":
        print("\nError:", event)

    elif event["type"] == "done":
        print("\n")