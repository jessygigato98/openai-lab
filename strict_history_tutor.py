import asyncio
from agents import Agent, Runner

'''
Agente de historia con rechazo estricto

🎯 Regla
    ✅ Solo responde historia
    ❌ Rechaza otras materias
'''

strict_history_agent = Agent({
    name:'History Tutor',
    instructions:(
        "You are a strict history tutor. "
        "Rules:\n"
        "1. Answer ONLY history-related questions.\n"
        "2. If the question is not about history, respond exactly with:\n"
        "'This question is outside my scope.'\n"
        "3. Do not speculate or invent facts.\n"
        "4. Keep answers concise and factual."
    ),
    model:"gpt-5.4",
})

async def main():
    questions = [
        "When did the Roman Empire fall?",
        "How does a neural network work?"
    ]
    for q in questions:
        print(f"\nQuestion: {q}")
        result = await Runner.run(strict_history_agent,q)
        print("Answer:", result.final_output)
    

if __name__ == "__main__":
    asyncio.run(main())

