"""MCP client: connects to the example server via HTTP, lists tools, and calls them."""

import asyncio

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

SERVER_URL = "http://127.0.0.1:8000/mcp"


async def main() -> None:
    async with streamable_http_client(SERVER_URL) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            # List tools
            tools_response = await session.list_tools()
            tools = tools_response.tools
            print("Available tools:", [t.name for t in tools])
            for t in tools:
                print(f"  - {t.name}: {t.description or '(no description)'}")

            # Call add(2, 3)
            add_result = await session.call_tool("add", {"a": 2, "b": 3})
            print("\nadd(2, 3) =>", _format_result(add_result))

            # Call multiply(4, 5)
            mul_result = await session.call_tool("multiply", {"a": 4, "b": 5})
            print("multiply(4, 5) =>", _format_result(mul_result))

            # Call get_current_time()
            time_result = await session.call_tool("get_current_time", {})
            print("get_current_time() =>", _format_result(time_result))

    print("\nDone.")


def _format_result(result) -> str:
    """Format call_tool result for display."""
    if getattr(result, "is_error", False):
        return f"(error: {result})"
    if hasattr(result, "content") and result.content:
        parts = []
        for block in result.content:
            text = getattr(block, "text", None)
            if text is None and isinstance(block, dict):
                text = block.get("text")
            if text is not None:
                parts.append(str(text))
        if parts:
            return " ".join(parts)
    if hasattr(result, "structured_content") and result.structured_content is not None:
        return str(result.structured_content)
    return str(result)


if __name__ == "__main__":
    asyncio.run(main())
