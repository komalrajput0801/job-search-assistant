# =======================================================================================================
# AGENTS SCOPE
# 1. Retrieve job listings from multiple sources
# 2. Retrieve user's resume
# 3. Extract skills and experience from resume
# 4. Extract job requirements from job listings
# 5. Match skills and experiemce with the job requirements
# 6. Score each match
# 7. Return suitable jobs with explanations
# =======================================================================================================
from helpers import verify_experience_areas
from llm_client import LLMClient
from prompts import CANDIDATE_EXTRACTION_SYSTEM_PROMPT
from schemas import CandidateProfile
from tools import search_jobs, get_resume


def extract_candidate_profile(resume_text: str) -> CandidateProfile:
    llm = LLMClient()
    user_prompt = """
    Extract the candidate information from the given resume text
    {resume_text}
    """
    response = llm.complete_structured(
        system=CANDIDATE_EXTRACTION_SYSTEM_PROMPT,
        user=user_prompt.format(resume_text=resume_text),
        schema=CandidateProfile
    )
    return response


def run_agent():
    resume_response = get_resume("data/sample_resume.txt")

    if resume_response.status != "success":
        raise RuntimeError(resume_response.error)
    print("Successfully fetched resume data.")
    resume_text = resume_response.data
    print("Extracting candidate information from the given resume text.")
    response = extract_candidate_profile(resume_text)
    print("Successfully extracted candidate information from the given resume text.")
    print(f"Response:{response}")
    print("Verifying Experience Areas.")
    verified, unverified = verify_experience_areas(
        response.experience_areas,
        resume_text
    )
    print("Successfully verified experience areas.")


if __name__ == "__main__":
    run_agent()