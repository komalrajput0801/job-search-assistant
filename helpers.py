from schemas import ExperienceArea


def verify_experience_areas(experience_areas: list[ExperienceArea], resume_text: str):
    verified = []
    unverified = []
    for item in experience_areas:
        if item.evidence.lower() not in resume_text.lower():
            unverified.append(item)
        else:
            verified.append(item)
    return verified, unverified
