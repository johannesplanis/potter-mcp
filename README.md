# Potter MCP Server

A minimal MCP (Model Context Protocol) server that provides access to Harry Potter universe data through the Potter API.

## Features

- **find_spells_by_effect**: Search for Harry Potter spells by their effects or use cases
- **get_character_details**: Get detailed information about Harry Potter characters
- **list_all_spells**: Get a complete list of all available Harry Potter spells

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the server:
```bash
python -m src.potter_mcp.server
```

## Tools

### find_spells_by_effect
Search for spells by their effect or use case.

**Parameters:**
- `effect` (string): The effect to search for (e.g., "protection", "light", "healing")

**Example:**
```json
{
  "effect": "protection"
}
```

### get_character_details
Get detailed information about a Harry Potter character.

**Parameters:**
- `name` (string): Character's name (full name or nickname)

**Example:**
```json
{
  "name": "Harry"
}
```

### list_all_spells
Get a complete list of all available Harry Potter spells.

**Parameters:**
None

**Example:**
```json
{}
```

## Project Structure

```
src/
├── potter_mcp/
│   ├── __init__.py
│   ├── server.py          # Main MCP server
│   ├── api_client.py      # Potter API client
│   ├── models.py          # Pydantic data models
│   └── tools.py           # MCP tool implementations
└── __main__.py            # Entry point
```

## Data Source

This server uses the [Potter API](https://github.com/fedeperin/potterapi) by @fedeperin to fetch Harry Potter universe data.
