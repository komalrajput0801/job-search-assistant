from pydantic import BaseModel, StrictFloat
from typing import Optional

class CandidateProfile(BaseModel):
    total_experience: StrictFloat
    current_role: Optional[str] = None
    skills: list[str] | None
    experience_areas: list[str]
    education: Optional[str] = None


# 1. Valid profile
# profile = CandidateProfile.model_validate({
#     "total_experience": 4.0,
#     "current_role": "Software Engineer",
#     "skills": ["Python", "Django", "PostgreSQL"],
#     "experience_areas": ["Backend Development", "Data Engineering"],
#     "education": "B.Tech Computer Science"
# })
#
# print(profile.model_dump())
#
# # 2. Missing required field
# try:
#     profile = CandidateProfile.model_validate({
#         "total_experience": 4.0,
#         "skills": ["Python"],
#         "experience_areas": ["Backend Development"]
#     })
#     print(profile.model_dump())
# except Exception as e:
#     print(e)
#
# # 3. Invalid Input
# try:
#     CandidateProfile.model_validate({
#         "total_experience": "four years",
#         "current_role": "Software Engineer",
#         "skills": ["Python", "Django"],
#         "experience_areas": ["Backend Development"],
#         "education": "B.Tech Computer Science"
#     })
# except Exception as e:
#     print(e)