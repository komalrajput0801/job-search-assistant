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
    response = llm.complete_structured(system=CANDIDATE_EXTRACTION_SYSTEM_PROMPT, user=user_prompt, schema=CandidateProfile)
    print(response)


def run_agent():
    resume_text = get_resume("data/sample_resume.txt")
    extract_candidate_profile(resume_text)


if __name__ == "__main__":
    run_agent()