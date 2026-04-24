import asyncio
from agents import Agent, Runner
from mcp.mcp_server import MCPServer
from mcp.mcp_client import MCPClient

tools = [
    {
        "type": "function",
        "function": {
            "name": "search_docs",
            "description": "Search OpenAI API documentation",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"}
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_pricing",
            "description": "Get OpenAI API pricing information",
            "parameters": {
                "type": "object",
                "properties": {
                    "topic": {"type": "string"}
                },
                "required": ["topic"]
            }
        }
    }
]

# MCP setup
mcp_server = MCPServer()
mcp_client = MCPClient(mcp_server)

# Agent
openai_agent = Agent(
    name="OpenAI API MCP Agent",
    instructions=(
        "You are an expert in the OpenAI API.\n"
        "Use tools when you need documentation or pricing information.\n"
        "Do not invent information."
    ),
    model="gpt-5.4",
)

async def run_agent(question: str):
    response = await Runner.run(
        openai_agent,
        question,
        tools=tools
    )

    output = response.output[0]

    # ¿Pidió tool?
    if output["type"] == "tool_call":
        tool_name = output["name"]
        args = output["arguments"]

        # 👉 aquí entra el MCP server
        tool_result = mcp_client.run_tool(tool_name, args)

        final_response = await Runner.run(
            openai_agent,
            [
                {
                    "role": "tool",
                    "tool_name": tool_name,
                    "content": tool_result
                }
            ]
        )
        return final_response.final_output

    return response.final_output