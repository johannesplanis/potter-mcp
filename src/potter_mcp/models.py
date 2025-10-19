"""Pydantic models for Potter API data."""

from pydantic import BaseModel, ConfigDict, Field
from typing import List


class Spell(BaseModel):
    """Model for a Harry Potter spell."""
    spell: str
    use: str
    index: int


class Character(BaseModel):
    """Model for a Harry Potter character."""
    model_config = ConfigDict(populate_by_name=True)

    full_name: str = Field(alias="fullName")
    nickname: str
    hogwarts_house: str = Field(alias="hogwartsHouse")
    interpreted_by: str = Field(alias="interpretedBy")
    children: List[str]
    image: str
    birthdate: str
    index: int
