import asyncio
from agents import Agent, Runner

'''
Agente con formato obligatorio

🎯 Regla
    ✅ Siempre responde en bullets
    ✅ Máximo 3 puntos
    ❌ Nada fuera del formato
'''

format_agent = Agent(
    name="Strict Format Agent",
    instructions=(
        "You answer ONLY in bullet points.\n"
        "Rules:\n"
        "1. Use a maximum of 3 bullet points.\n"
        "2. Each bullet must be one sentence.\n"
        "3. Do not include any text outside the bullets."
    ),
    model="gpt-5.4",
)

async def main():
    question = "Explain the causes of World War I"
    result = await Runner.run(format_agent, question)
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())