import asyncio
from xml.parsers.expat import model
from agents import Agent, Runner

'''
Agente que exige información suficiente

🎯 Regla
    ✅ Solo responde si la pregunta es clara
    ❌ Pide aclaración si es ambigua
'''

clarity_agent = Agent(
   { name:"Clarity Enforcer Agent",
    instructions:(
            "You answer questions only if they are clear and specific.\n"
            "Rules:\n"
            "1. If the question is ambiguous or missing details, ask ONE clarification question.\n"
            "2. Do NOT answer until clarification is provided.\n"
            "3. Be concise."
        ),
    model:"gpt-5.4",}
)

async def main():
    questions = [
        "Tell me about the war",
        "Explain the causes of World War I"
    ]
    
    
    for q in questions:
        print(f"\nQuestion: {q}")
        result = await Runner.run(clarity_agent, q)
        print("Answer:", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())


