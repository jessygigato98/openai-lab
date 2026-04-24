from agents import Agent, Runner
import asyncio

english_agent = Agent({
    name:"English Rewriter",
    instructions :(
        "You rewrite the user's text in clear, professional English."
        "Do not add new information."
    ),
    model:"gpt-5.4"    
})

async def main():
    user_text = "i want to learn how to code but i dont know where to start"
    result = await Runner.run(english_agent,user_text)
    print(result.final_output)
    
if __name__ == "__main__":
    asyncio.run(main())
