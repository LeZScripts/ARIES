from langchain.tools import tool
from app.data_loader import load_json


@tool
def get_skills() -> dict:
    """Retrieve Lekhit's technical skills grouped by category."""

    skills = load_json("skills.json")

    result = {}

    for category in skills:
        category_name = category["name"]

        result[category_name] = [
            skill["name"] for skill in category["items"]
        ]

    return result