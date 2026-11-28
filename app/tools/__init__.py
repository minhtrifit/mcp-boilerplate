from mcp.server.fastmcp import FastMCP

from app.tools.auth import register as register_auth_tools
from app.tools.hello import register as register_hello_tools


def register_tools(mcp: FastMCP) -> None:
    register_hello_tools(mcp)
    register_auth_tools(mcp)
