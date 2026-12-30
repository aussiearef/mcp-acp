import asyncio
import os
from dotenv import load_dotenv
from openai import AsyncOpenAI 
from mcp import ClientSession,types
from mcp.client.streamable_http import streamable_http_client
from mcp.types import TextContent
from mcp.client.session import ClientRequestContext

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

MODEL = os.getenv("OPENAI_MODEL", "gpt-6-luna")
llm_client = AsyncOpenAI(api_key=OPENAI_API_KEY)

async def sampling_handler(context: ClientRequestContext, params: types.CreateMessageRequestParams) -> types.CreateMessageResult:
    prompt_text = params.messages[0].content.text
    
    # Call LLM 
    response = await llm_client.chat.completions.create(
        model=MODEL,
        reasoning_effort="none",
        max_completion_tokens=params.max_tokens,
        messages=[{"role": "user", "content": prompt_text}]
    )
    llm_output = response.choices[0].message.content

    return types.CreateMessageResult(
        role="assistant",
        content=TextContent(type="text", text=llm_output),
        model=MODEL
    )

async def main():
    server_url = "http://localhost:8000/mcp"
    topic = input("Enter a topic for a poem:")
    async with streamable_http_client(server_url) as (
        read_stream,
        write_stream,
    ):
        async with ClientSession(read_stream, write_stream, sampling_callback=sampling_handler) as session:
            await session.initialize()
            tool_result = await session.call_tool(name="generate_poem",
                                  arguments={"topic": topic})
            print(tool_result.content[0].text) 


if __name__ == "__main__":
    async def run():
        async with llm_client:
            await main()

    asyncio.run(run())

