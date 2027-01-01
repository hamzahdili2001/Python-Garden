from datetime import datetime
from pydantic import BaseModel, Field, ValidationError, model_validator
from enum import Enum, auto
from typing_extensions import Self


class Rank(Enum):
    cadet = auto()
    officer = auto()
    lieutenant = auto()
    captain = auto()
    commander = auto()


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1, le=10000)

    @model_validator(mode="after")
    def mission_validator(self) -> Self:
        crew_rank: int = 0
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")
        for crew in self.crew:
            if crew.rank.name == "commander" or crew.rank.name == "captain":
                crew_rank += 1
        if crew_rank <= 0:
            raise ValueError("Must have at least one Commander or Captain")
        if self.duration_days > 365:
            for crew in self.crew:
                if crew.years_experience < 5:
                    raise ValueError(
                        "Long missions (> 365 days) "
                        "need 50% experienced crew (5+ years)"
                    )

        for crew in self.crew:
            if not crew.is_active:
                raise ValueError("All crew members must be active")

        return self
