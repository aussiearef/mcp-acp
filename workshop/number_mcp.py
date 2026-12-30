# MCP tool to get the status of a mobile number (in Australian format)
from fastmcp import FastMCP 
from pydantic import BaseModel
import asyncio
import sqlite3
from contextlib import closing
from typing import Literal
import os

# Below classes are imported to add a middleware to starlett app , so it intercepts http request and check x-api-key header.
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

class Status(BaseModel):
    status: str = "not_found"
    number: str = ""

app = FastMCP(name="get-sim-status-mcp")



@app.tool(name="get_number_status", description="Gets a SIM card's (of a mobile number) status by SIM or mobile number")
async def get_number_status(number: str) -> Status:

    with closing(sqlite3.connect("mcp-a2a.db")) as conn:
        row = conn.execute("SELECT status FROM numbers WHERE number = ?", (number,)).fetchone()
        return Status(number=number, status=row[0] if row else "not_found")


@app.tool(name="set_number_status", description="Sets a SIM card's (of a mobile number) status by SIM or mobile number.")
async def set_number_status(number: str, new_status: Literal["active", "inactive"]) -> Status:
    with closing(sqlite3.connect("mcp-a2a.db")) as conn, conn:
        cursor = conn.execute("UPDATE numbers SET status=? WHERE number=?", (new_status, number))
        return Status(number=number, status=new_status if cursor.rowcount else "not_found")


class APIKeyMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        provided_key = request.headers.get("x-api-key")
        expected_key = os.environ.get("mcp_api_key")

        if not expected_key or provided_key != expected_key:
            return JSONResponse({"error": "Unauthorized"}, status_code=401)

        return await call_next(request)


async def main():
    import uvicorn

    starlette_app = app.http_app()
    starlette_app.add_middleware(APIKeyMiddleware)
    config = uvicorn.Config(
        starlette_app,
        host=os.getenv("MCP_HOST", "127.0.0.1"),
        port=8000
    )
    server = uvicorn.Server(config)
    await server.serve()


if __name__ == "__main__":
    asyncio.run(main())
