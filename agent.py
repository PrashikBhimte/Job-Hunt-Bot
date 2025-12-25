import os
from google import genai
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

server_params = StdioServerParameters(
    command="python",
    args=["server.py"]
)

async def run_agent():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            gemini_tool_definitions = []
            
            for tool in tools.tools:
                gemini_tool_definitions.append({
                    "function_declarations": [{
                        "name": tool.name,
                        "description": tool.description,
                        "parameters": tool.inputSchema
                    }]
                })

            chat = client.chats.create(
                model="gemini-2.5-flash",
                config={"tools": gemini_tool_definitions}
            )

            user_input = input("User: ")

            while True:
                response = chat.send_message(user_input)

                if not response.candidates[0].content.parts[0].function_call:
                    print(f"Agent: {response.text}")
                    break

                for part in response.candidates[0].content.parts:
                    if part.function_call:
                        call = part.function_call
                        # print(f"🛠️  Executing: {call.name} with {call.args}")
                        result = await session.call_tool(call.name, arguments=call.args)
                        # print(f"🛠️  Result: {result.content}")
                        user_input = str(result.content)

        
if __name__ == "__main__":
    asyncio.run(run_agent())