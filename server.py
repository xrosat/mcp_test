"""MCP server exposing example tools (add, multiply, get_current_time)."""

from datetime import datetime

from mcp.server import FastMCP

mcp = FastMCP(name="Example Server")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers and return the sum."""
    return a + b


@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers and return the product."""
    return a * b


@mcp.tool()
def get_current_time() -> str:
    """Return the current date and time in ISO format."""
    return datetime.now().isoformat()


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
