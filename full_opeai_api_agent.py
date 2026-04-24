from agents import Agent, Runner
import asyncio

# tool que valida si la pregunta es sobre OpenAI API (guardrail)
def is_openai_api_question(question: str) -> bool:
    keywords = [
        "openai",
        "openai api",
        "gpt",
        "responses api",
        "agents sdk",
        "tools",
        "models",
        "tokens",
        "billing",
        "rate limits"
    ]

    question_lower = question.lower()
    return any(k in question_lower for k in keywords)


openai_api_agent = Agent(
    name="Strict OpenAI API Agent",
    instructions=(
        "You are an expert in the OpenAI API.\n"
        "Rules:\n"
        "1. Answer ONLY questions related to the OpenAI API.\n"
        "2. Do not speculate or invent facts.\n"
        "3. If you do not know the answer, say 'I don't know.'\n"
        "4. Use a maximum of 2 short paragraphs.\n"
        "5. Be precise and technical."
    ),
    model="gpt-5.4",
)


async def run_strict_agent(question: str):
    if not is_openai_api_question(question):
        return "This question is outside the OpenAI API scope."

    result = await Runner.run(openai_api_agent, question)
    return result.final_output


async def main():
    questions = [
        "How do OpenAI tools work?",
        "How does a neural network work?",
        "What is the Agents SDK in OpenAI?"
    ]

    for q in questions:
        print(f"\nQuestion: {q}")
        answer = await run_strict_agent(q)
        print("Answer:", answer)


if __name__ == "__main__":
    asyncio.run(main())

