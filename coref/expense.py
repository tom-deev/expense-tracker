import uuid
from datetime import date
from pydantic import BaseModel, field_validator, Field
from coref.category import is_valid_category


class Expense(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    title: str
    amount: float
    category: str
    date: str  # stored as "YYYY-MM-DD" string
    note: str = ""

    @field_validator("amount")
    @classmethod
    def amount_must_be_positive(cls, value):
        if value <= 0:
            raise ValueError("Amount must be greater than 0")
        return round(value, 2)

    @field_validator("title")
    @classmethod
    def title_must_not_be_empty(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("Title cannot be empty")
        return value

    @field_validator("category")
    @classmethod
    def category_must_be_valid(cls, value):
        if not is_valid_category(value):
            raise ValueError(f"'{value}' is not a valid category")
        return value

    @field_validator("date")
    @classmethod
    def date_must_be_valid(cls, value):
        try:
            date.fromisoformat(value)
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format")
        return value

    def to_dict(self) -> dict:
        return self.model_dump()