"""MCP server that serves a random joke over stdio."""

import random

from mcp.server.mcpserver import MCPServer

JOKES: tuple[str, ...] = (
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "There are 10 kinds of people: those who understand binary and those who don't.",
    "A SQL query walks into a bar, walks up to two tables and asks: 'Can I join you?'",
    "Why did the developer go broke? He used up all his cache.",
    "I would tell you a UDP joke, but you might not get it.",
    "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
    "Why do Java developers wear glasses? Because they don't C#.",
    "It works on my machine. Then we'll ship your machine.",
)

mcp = MCPServer("joke-server")


def pick_joke(rng: random.Random | None = None) -> str:
    """Return a random joke from the built-in collection."""
    return (rng or random).choice(JOKES)


@mcp.tool()
def random_joke() -> str:
    """Get a random joke."""
    return pick_joke()


if __name__ == "__main__":
    mcp.run(transport="stdio")
