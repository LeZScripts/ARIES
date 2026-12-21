from langchain.tools import tool
from app.tools.projects import get_projects
from app.tools.skills import get_skills


@tool
def compare_skills(requirements: list[str]) -> dict:
    """Compare technologies explicitly required in a
    job description with Lekhit's portfolio."""

    skills = get_skills.invoke({})
    projects = get_projects.invoke({})

    listed = {
        s.lower()
        for group in skills.values()
        for s in group
    }

    result = {}

    for skill in requirements:

        key = skill.strip().lower()

        matches = [
            p["title"]
            for p in projects
            if key in [t.lower() for t in p["tech"]]
        ]

        if matches:
            result[skill] = matches

        elif key in listed:
            result[skill] = "Listed in skills"

        else:
            result[skill] = "Needs verification"

    return result