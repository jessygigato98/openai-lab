import asyncio
from agents import Agent,Runner

openai_api_agent = Agent({
    name: "OpenAI API Agent",
    instructions:(
        "You are an expert in the OpenAI API."
        "Rules:\n"
        "1. Answer ONLY questions related to OpenAI API."
        "2. If the question is not about OpenAI API, respond with:\n"
        "'This question is outside the OpenAI API scope.'"
        "3. Do not speculate or invent facts. If you don't know the answer, say 'I don't know.'"
        "4. Maximum of 2 paragraphs"
    ),
    model:"gpt-5.4"
}) 

async def main():
    questions =[
        "How do OpenAI tools work?",
        "How does a neural network work?" # DEBE ser rechazado con el texto exacto.
    ]
    
if __name__ == "__main__":
    asyncio.run(main())