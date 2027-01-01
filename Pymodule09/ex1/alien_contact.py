from typing_extensions import Self
from pyexpat.errors import messages
from datetime import datetime
from enum import Enum, auto
from pydantic import BaseModel, Field, model_validator, ValidationError


class ContactType(Enum):
    radio = auto()
    visual = auto()
    physical = auto()
    telepathic = auto()


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0, le=10)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str = Field(default="", max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def validation(self) -> Self:
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC' (Alien Contact)")
        if not self.is_verified:
            raise ValueError("Physical contact reports must be verified")
        if self.witness_count < 3:
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError(
                "Strong signals (> 7.0) should include received messages"
            )
        return self


def main() -> None:
    print("=" * 40)
    contact: AlienContact = AlienContact(
        contact_id="AC_2024_001",
        contact_type=ContactType(2),
        location="Area 51, Nevada",
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="Greetings from Zeta Reticuli",
        is_verified=True,
        timestamp=datetime.now()
    )
    contact.validation
    print("Valid contact report:")
    print(f"ID: {contact.contact_id}")
    print(f"Type: {contact.contact_type.name}")
    print(f"Location: {contact.location}")
    print(f"Duration: {contact.duration_minutes} minutes")
    print(f"Witnesses: {contact.witness_count}")
    print(f"Message: {contact.message_received}")
    print("=" * 40)
    contact: AlienContact = AlienContact(
        contact_id="AC_2024_001",
        contact_type=ContactType(2),
        location="Area 51, Nevada",
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=2,
        message_received="Greetings from Zeta Reticuli",
        is_verified=True,
        timestamp=datetime.now()
    )
    contact.validation
    print("Valid contact report:")
    print(f"ID: {contact.contact_id}")
    print(f"Type: {contact.contact_type.name}")
    print(f"Location: {contact.location}")
    print(f"Duration: {contact.duration_minutes} minutes")
    print(f"Witnesses: {contact.witness_count}")
    print(f"Message: {contact.message_received}")


if __name__ == "__main__":
    print("Alien Contact Log Validation")
    try:
        main()
    except ValidationError as e:
        print("Expected validation error:")
        for er in e.errors():
            print(er.get("msg"))
