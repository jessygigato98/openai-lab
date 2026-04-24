class MCPServer:
    def __init__(self):
        self.tools = {
            "search_docs": self.search_docs,
            "get_pricing": self.get_pricing,
        }

    def search_docs(self, query: str) -> str:
        return f"[MCP] Documentation result for: {query}"

    def get_pricing(self, topic: str) -> str:
        return f"[MCP] Pricing info for: {topic}"

    def call_tool(self, name: str, arguments: dict) -> str:
        if name not in self.tools:
            return "[MCP] Tool not found"

        return self.tools[name](**arguments)