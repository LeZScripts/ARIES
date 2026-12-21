#get_about()
from langchain.tools import tool
from app.data_loader import load_json


@tool
def get_about() -> dict:
    """Retrieve Lekhit's introduction, professional role,
    location, background and job availability."""

    profile = load_json("profile.json")

    return {
        "name": profile["name"],
        "role": profile["role"],
        "location": profile["location"],
        "intro": profile["intro"],
        "bio": profile["bio"],
        "availability": profile["availability"]
    }

#get_education()    
@tool
def get_education() -> dict:
    """Retrieve Lekhit's college, degree, academic years,
    CGPA and certifications."""

    return load_json("education.json")

#get_experience(
@tool
def get_experience() -> list:
    """Retrieve Lekhit's professional work experience
    and internships."""

    experience = load_json("experience.json")

    if not experience:
        return [{"message": "No professional experience listed yet."}]

    return experience

#get_social_links()
@tool
def get_social_links() -> dict:
    """Retrieve Lekhit's public GitHub, LinkedIn,
    X and email contact information."""

    return load_json("socials.json")

#get_resume()
@tool
def get_resume() -> dict:
    """Retrieve the download link for Lekhit's resume or CV."""

    profile = load_json("profile.json")

    base_url = "https://lekhit-portfolio.vercel.app"

    resume_url = base_url + profile["resume"]

    return {
        "resume_url": resume_url
    }
    
