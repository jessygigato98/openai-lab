import asyncio
from agents import Agent, Runner

history_agent = Agent({
    name:"History Tutor",
    instructions:(
        "You are a history tutor. "
        "Answer questions clearly, concisely, and factually. "
        "If the question is ambiguous, ask for clarification." 
    ),
    model:"gpt-5.4",
})

async def main():
    question = "When did the Roman Empire fall?"
    # question = "Explain the causes of World War I in three points."
    # question = "Did the Roman Empire fall in 476 AD or later?"
    result = await Runner.run(history_agent,question)
    print(result.final_output)
    
if __name__ == "__main__":
    asyncio.run(main())
