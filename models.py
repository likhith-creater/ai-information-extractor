from pydantic import BaseModel, Field


class ExtractedInformation(BaseModel):
    name: str | None = None
    email: str | None = None
    phone: str | None = None
    education: str | None = None
    skills: list[str] = Field(default_factory=list)
    experience: str | None = None
    location: str | None = None
    summary: str | None = None
