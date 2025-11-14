from mcp.server.fastmcp import FastMCP
import random

# FastMCP server instance; the CLI discovers this variable automatically.
mcp = FastMCP("MCP_Demo")

@mcp.tool()
def roll(sides: int, adv: bool) -> int:
    """
    Roll a die with the number of `sides` that are passed in as a prarameter.
    Return the number that has been roled bounded by 1 to N 
    where n is the number of `sides`.
    If `adv` is true, then roll two dice and return the higher value.
    """
    roll_1 = random.randint(1, sides)
    roll_2 = random.randint(1, sides)
    if adv and roll_2 > roll_1:
        return roll_2
    return roll_1

# @mcp.tool()
# def roll_n_d6(number_of_rolls: int) -> list[int]:
#     """
#     Roll N six sided dice.
#     Return the rolled values in an array
#     """
#     results = []
#     for i in range(number_of_rolls):
#         results.append(random.randint(1, 6))
#     return results