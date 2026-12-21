from langchain.agents import create_agent
from app.config import llm
from app.prompts import SYSTEM_PROMPT
from app.memory import memory
from app.middleware import (
    summarization,
    handle_tool_errors,
    rate_limit_fallback
)
from app.tools.recruiter import compare_skills

from app.tools.projects import (
    get_projects,
    get_project_details,
    search_projects
)

from app.tools.skills import get_skills

from app.tools.profile import (
    get_about,
    get_education,
    get_experience,
    get_social_links,
    get_resume
)


tools = [
    get_projects,
    get_project_details,
    search_projects,
    get_skills,
    get_about,
    get_education,
    get_experience,
    get_social_links,
    get_resume,
    compare_skills
]


agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=SYSTEM_PROMPT,
    checkpointer=memory,
    middleware=[
        summarization,
        handle_tool_errors,
        rate_limit_fallback
    ]
)