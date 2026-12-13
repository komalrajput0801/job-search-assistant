import json
from dataclasses import dataclass, field


@dataclass
class JobListingResponse:
    status: str
    data: list[dict]
    error: str | None = None
    sources_searched: list[str] = field(default_factory=list)
    failed_sources: list[str] = field(default_factory=list)


def search_jobs(role: str, city: str):
    try:
        with open("data/sample_jobs.json", "r") as f:
            jobs = json.load(f)
            filtered_jobs = list(filter(lambda x : x["title"].lower() == role.lower() and x["location"].lower() == city.lower(), jobs))
            return JobListingResponse(status="success", data=filtered_jobs)
    except FileNotFoundError as e:
        return JobListingResponse(status="error", data=[], error=str(e))
    except json.JSONDecodeError:
        return JobListingResponse(status="error", data=[], error="Unable to parse sample_jobs json file")



print(search_jobs("Software Engineer", "Bangalore"))