from mcp.server.fastmcp import FastMCP

from app.config import settings


def register(mcp: FastMCP) -> None:
    @mcp.tool()
    def hello(name: str = "World") -> str:
        """Test MCP server connection."""
        return f"Hello {name}! Welcome to {settings.APP_NAME}."
