import json
from app.tools.profile import get_resume

response = get_resume.invoke({})

print(json.dumps(response, indent=4))