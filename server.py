from mcp.server.fastmcp import FastMCP
import random

# FastMCP server instance; the CLI discovers this variable automatically.
mcp = FastMCP("MCP_Demo")

@mcp.tool()
def reverse_text(message: str) -> str:
    """
    Reverse the input string.
    Returns the reversed text.
    """
    return message[::-1]

@mcp.tool()
def word_count(text: str, unique: bool = True) -> dict:
    """
    Count words in `text`.
    If `unique` is True, returns unique word counts; otherwise total words and unique words.
    Normalizes by lowercasing and splitting on whitespace.
    """
    tokens = [t for t in text.lower().split() if t.strip()]
    if unique:
        counts = {}
        for t in tokens:
            counts[t] = counts.get(t, 0) + 1
        return {"unique_counts": counts, "unique": len(counts), "total": len(tokens)}
    else:
        # Just return simple totals
        return {"total": len(tokens), "unique": len(set(tokens))}

@mcp.tool()
def roll(sides: int, adv: bool) -> int:
    """
    Roll a die with the number of `sides` that are passed in as a prarameter.
    Return the number that has been roled bounded by 1 to N where n is the number of `sides`.
    If `adv` is true, then roll two dice and return the higher value.
    """
    roll_1 = random.randint(1, sides)
    roll_2 = random.randint(1, sides)
    if adv and roll_2 > roll_1:
        return roll_2
    return roll_1