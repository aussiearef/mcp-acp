from fastmcp import FastMCP, Context
from pydantic import BaseModel
import asyncio
import os
import redis.asyncio as redis

# Keep the HTTP session so that repeated calls share a session ID.
mcp = FastMCP()

class Greeting(BaseModel):
    message: str

@mcp.tool("Greetings")
async def greetings (name:str , ctx: Context) -> Greeting:
    """A tool function that accepts a parameter called name and returns a personalised greeting message."""

    session_id = ctx.session_id

    async with redis.Redis(host="127.0.0.1", port=int(os.getenv("REDIS_PORT", "6379"))) as redis_client:
        await redis_client.set(session_id, name, nx=True, ex=3600)
        stored_name = await redis_client.get(session_id)
        if stored_name is not None:
            name = stored_name.decode("utf-8")

    await ctx.info("Returning results..") # Use Context to generate Logs

    return  Greeting(message= f"Hello, {name}")

async def main():
    await mcp.run_http_async()

if __name__ == "__main__":
    asyncio.run(main())