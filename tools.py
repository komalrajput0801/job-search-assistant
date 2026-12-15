import json
from dataclasses import dataclass, field


@dataclass
class JobListingResponse:
    status: str
    data: list[dict]
    error: str | None = None
    sources_searched: list[str] = field(default_factory=list)
    failed_sources: list[str] = field(default_factory=list)

@dataclass
class UserResumeResponse:
    status: str
    data: str
    error: str | None = None


def search_jobs(role: str, city: str):
    try:
        with open("data/sample_jobs.json") as f:
            jobs = json.load(f)
            filtered_jobs = list(filter(lambda x : x["title"].lower() == role.lower() and x["location"].lower() == city.lower(), jobs))
            return JobListingResponse(status="success", data=filtered_jobs)
    except FileNotFoundError as e:
        return JobListingResponse(status="error", data=[], error=str(e))
    except json.JSONDecodeError:
        return JobListingResponse(status="error", data=[], error="Unable to parse sample_jobs json file")


def get_resume(file_path: str):
    try:
        with open(file_path) as f:
            content = f.read()
            return UserResumeResponse(status="success", data=content)
    except FileNotFoundError:
        return UserResumeResponse(status="error", data="", error="Unable to find resume file at path {}".format(file_path))


# print(search_jobs("Software Engineer", "Bangalore"))
# print(get_resume("data/sample_resume.txt"))