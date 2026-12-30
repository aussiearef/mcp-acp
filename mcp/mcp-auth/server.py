import asyncio
import os

from fastmcp import FastMCP
from fastmcp.server.auth.providers.jwt import JWTVerifier
from pydantic import BaseModel

# Use the issuer exactly as it appears in the access token, including any trailing slash.
OAUTH_ISSUER = os.environ["OAUTH_ISSUER"]
JWKS_URI = OAUTH_ISSUER.rstrip("/") + "/.well-known/jwks.json"
AUDIENCE = os.environ["AUDIENCE"]

# Check the signature and claims before accepting any MCP request.
verifier = JWTVerifier(jwks_uri=JWKS_URI, issuer=OAUTH_ISSUER,
                       audience=AUDIENCE, algorithm="RS256")
mcp = FastMCP(auth=verifier)


class Greeting(BaseModel):
    message: str


@mcp.tool("Greetings")
async def greetings(name: str) -> Greeting:
    """A tool function that accepts a parameter called name and returns a personalised greeting message."""
    return Greeting(message=f"Special greetings to, {name}")


async def main():
    await mcp.run_http_async(stateless_http=True)


if __name__ == "__main__":
    asyncio.run(main())
