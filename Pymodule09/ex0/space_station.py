from pydantic import BaseModel, Field, ValidationError
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(gt=1, le=20)
    power_level: float = Field(ge=0, le=100)
    oxygen_level: float = Field(ge=0, le=100)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: str = Field(default="", max_length=200)


def main() -> None:
    print("=" * 40)
    obj: SpaceStation = SpaceStation(
        station_id="ISS001", name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance="2027-01-01T00:00:00+00:00"
    )
    print("Valid station created:")
    print(f"ID: {obj.station_id}")
    print(f"Name: {obj.name}")
    print(f"Crew: {obj.crew_size} people")
    print(f"Power: {obj.power_level}%")
    print(f"Oxygen: {obj.oxygen_level}%")
    print("Status: ", end="")
    if obj.is_operational:
        print("Operational")
    else:
        print("Not Operational")
    print("=" * 40)

    print("Expected validation error:")
    try:
        SpaceStation(
            station_id="ISS001", name="International Space Station",
            crew_size=21,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime.now()
        )
    except ValidationError as e:
        for error in e.errors():
            print(error.get("msg"))


if __name__ == "__main__":
    try:
        print("Space Station Data Validation")
        main()
    except (Exception, ValidationError) as e:
        print(e)
