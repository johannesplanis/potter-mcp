"""MCP tools for Potter API interactions."""

from typing import Any, List
from mcp.types import Tool
from mcp.types import TextContent, ImageContent, EmbeddedResource
from .api_client import PotterAPIClient
from .models import Spell, Character


class PotterTools:
    """Tools for interacting with Potter API data."""
    
    def __init__(self):
        self.api_client = PotterAPIClient()
    
    def get_tool_definitions(self) -> List[Tool]:
        """Return the list of available tools."""
        return [
            Tool(
                name="find_spells_by_effect",
                description="Find Harry Potter spells by their effect or use case",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "effect": {
                            "type": "string",
                            "description": "The effect or use case to search for (e.g., 'protection', 'light', 'healing')"
                        }
                    },
                    "required": ["effect"]
                }
            ),
            Tool(
                name="get_character_details",
                description="Get detailed information about a Harry Potter character",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "name": {
                            "type": "string",
                            "description": "The character's name (full name or nickname)"
                        }
                    },
                    "required": ["name"]
                }
            ),
            Tool(
                name="list_all_spells",
                description="Get a complete list of all Harry Potter spells",
                inputSchema={"type": "object", "properties": {}}
            )
        ]
    
    async def find_spells_by_effect(self, effect: str) -> List[TextContent]:
        """Find spells that match the given effect description."""
        try:
            spells = await self.api_client.get_spells()
            
            # Simple fuzzy search through spell uses
            matching_spells = []
            effect_lower = effect.lower()
            
            for spell in spells:
                if effect_lower in spell.use.lower():
                    matching_spells.append(spell)
            
            if not matching_spells:
                return [TextContent(
                    type="text",
                    text=f"No spells found with effect matching '{effect}'"
                )]
            
            # Format results
            result_text = f"Found {len(matching_spells)} spell(s) with effect '{effect}':\n\n"
            
            for spell in matching_spells:
                result_text += f"**{spell.spell}**\n"
                result_text += f"Effect: {spell.use}\n\n"
            
            return [TextContent(type="text", text=result_text)]
        
        except Exception as e:
            return [TextContent(
                type="text",
                text=f"Error searching spells: {str(e)}"
            )]
    
    async def get_character_details(self, name: str) -> List[TextContent]:
        """Get detailed information about a character."""
        try:
            characters = await self.api_client.get_characters()

            # Search by full name or nickname
            name_lower = name.lower()
            character = None

            for char in characters:
                # Check for exact substring match first
                if (name_lower in char.full_name.lower() or
                    name_lower in char.nickname.lower()):
                    character = char
                    break

                # Check if all words in search query appear in full name
                search_words = name_lower.split()
                full_name_lower = char.full_name.lower()
                if all(word in full_name_lower for word in search_words):
                    character = char
                    break
            
            if not character:
                return [TextContent(
                    type="text",
                    text=f"Character '{name}' not found"
                )]
            
            # Format character details
            result_text = f"**{character.full_name}**\n\n"
            result_text += f"Nickname: {character.nickname}\n"
            result_text += f"House: {character.hogwarts_house}\n"
            result_text += f"Birthdate: {character.birthdate}\n"
            result_text += f"Portrayed by: {character.interpreted_by}\n"
            
            if character.children:
                result_text += f"Children: {', '.join(character.children)}\n"
            else:
                result_text += "Children: None\n"
            
            result_text += f"\nImage: {character.image}"
            
            return [TextContent(type="text", text=result_text)]
        
        except Exception as e:
            return [TextContent(
                type="text",
                text=f"Error fetching character details: {str(e)}"
            )]
    
    async def list_all_spells(self) -> List[TextContent]:
        """Get a complete list of all Harry Potter spells."""
        try:
            spells = await self.api_client.get_spells()
            
            result_text = f"All available spells ({len(spells)} total):\n\n"
            for spell in spells:
                result_text += f"**{spell.spell}**\n{spell.use}\n\n"
            
            return [TextContent(type="text", text=result_text)]
        
        except Exception as e:
            return [TextContent(
                type="text",
                text=f"Error fetching spells: {str(e)}"
            )]
