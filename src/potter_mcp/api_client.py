"""Simple HTTP client for Potter API."""

import httpx
from typing import List
from .models import Spell, Character


class PotterAPIClient:
    """Simple client for Potter API without caching."""
    
    def __init__(self):
        self.base_url = "https://potterapi-fedeperin.vercel.app"
    
    async def get_spells(self) -> List[Spell]:
        """Fetch all spells from the Potter API."""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(f"{self.base_url}/en/spells")
                response.raise_for_status()
                spells_data = response.json()
                return [Spell(**spell) for spell in spells_data]
        except httpx.HTTPError as e:
            raise Exception(f"Failed to fetch spells: {e}")
        except Exception as e:
            raise Exception(f"Error processing spells data: {e}")
    
    async def get_characters(self) -> List[Character]:
        """Fetch all characters from the Potter API."""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(f"{self.base_url}/en/characters")
                response.raise_for_status()
                characters_data = response.json()
                return [Character(**character) for character in characters_data]
        except httpx.HTTPError as e:
            raise Exception(f"Failed to fetch characters: {e}")
        except Exception as e:
            raise Exception(f"Error processing characters data: {e}")