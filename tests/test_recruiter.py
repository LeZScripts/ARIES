import json
from app.tools.recruiter import compare_skills


response = compare_skills.invoke({
    "requirements": [
        "FastAPI",
        "SQL",
        "Docker",
        "AWS"
    ]
})

print(json.dumps(response, indent=4))