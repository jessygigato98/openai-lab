from agents import Agent, Runner
import asyncio
import json

'''
👉 Un agente experto en OpenAI API que PUEDE usar una tool para buscar información
👉 El agente decide cuándo usarla
👉 Tu código ejecuta la tool
👉 Respuesta final confiable
'''


'''NO es código que se ejecuta, es solo el esquema que el modelo ve
✅ El modelo ahora SABE que existe una herramienta
✅ Decide si la necesita o no
'''
tools = [
    {
        "type": "function",
        "function": {
            "name": "search_openai_docs",
            "description": (
                "Searches OpenAI API documentation and returns relevant information."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query related to OpenAI API documentation"
                    }
                },
                "required": ["query"]
            }
        }
    }
]

'''✅ En producción aquí:
    - se llamaría a una API
    - o se buscaría en docs reales
    - o se usaría un MCP server
'''
def search_openai_docs(query: str) -> str:
    fake_docs = {
        "tools": "Tools allow models to call external functions to extend their capabilities.",
        "agents sdk": "The Agents SDK provides code-first orchestration for agents, tools, and workflows.",
        "gpt-5.4": "GPT-5.4 is designed for long-running tasks, tool usage, and reliable execution.",
        "conversation state": "Conversation state allows maintaining context across multiple model interactions."
    }

    query_lower = query.lower()
    for key, value in fake_docs.items():
        if key in query_lower:
            return value

    return "No relevant documentation found."


openai_api_agent = Agent(
    name="OpenAI API Tool Agent",
    instructions=(
        "You are an expert in the OpenAI API.\n"
        "Rules:\n"
        "1. Answer ONLY questions related to the OpenAI API.\n"
        "2. If you need specific documentation details, use the search_openai_docs tool.\n"
        "3. Do not invent information.\n"
        "4. Use a maximum of 2 short paragraphs."
    ),
    model="gpt-5.4",
)

'''
✅ El agente elige si usar la tool
✅ La tool NO la ejecuta el modelo
✅ Tu código controla la ejecución
✅ El agente integra el resultado en su respuesta final
'''
async def run_agent_with_tools(question: str):
    response = await Runner.run(
        openai_api_agent,
        question,
        tools=tools
    )

    output = response.output[0]

    # ¿Pidió una tool?
    if output["type"] == "tool_call":
        tool_name = output["name"]
        args = output["arguments"]

        if tool_name == "search_openai_docs":
            result = search_openai_docs(args["query"])

            # Devolver resultado al agente
            final_response = await Runner.run(
                openai_api_agent,
                [
                    {
                        "role": "tool",
                        "tool_name": tool_name,
                        "content": result
                    }
                ]
            )
            return final_response.final_output
        
    # Si no usó tool
    return response.final_output

async def main():
    questions = [
        "What is GPT-5.4 used for?",
        "How do tools work in the OpenAI API?",
        "How does photosynthesis work?"
    ]

    for q in questions:
        print(f"\nQuestion: {q}")
        answer = await run_agent_with_tools(q)
        print("Answer:", answer)


if __name__ == "__main__":
    asyncio.run(main())
