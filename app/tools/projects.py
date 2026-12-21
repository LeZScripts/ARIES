from langchain.tools import tool
from app.data_loader import load_json

#get_projects()
@tool
def get_projects() -> list:
    """List project titles and technologies.
    Use get_project_details for descriptions and links."""

    projects = load_json("projects.json")

    return [
        {
            "title": project["title"],
            "tech": project["tech"]
        }
        for project in projects
    ]

#get_project_details(name)
@tool
def get_project_details(name: str) -> dict:
    """Retrieve detailed information about a specific project by its name."""

    projects = load_json("projects.json")

    for project in projects:
        if project["title"].lower() == name.lower():
            return project

    return {"error": "Project not found"}

#search_projects(skill)
@tool
def search_projects(skill: str) -> list:
    """Find all projects that use a specific technology or skill."""

    projects = load_json("projects.json")

    matched_projects = []

    for project in projects:
        technologies = [tech.lower() for tech in project["tech"]]

        if skill.strip().lower() in technologies:
            matched_projects.append(project)

    return matched_projects

