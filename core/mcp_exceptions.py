class MCPError(Exception):
    """Base exception for MCP automation brain."""
    pass


class UnknownPageError(MCPError):
    """Raised when MCP encounters an unknown Page Object."""
    pass
