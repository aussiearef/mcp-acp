import asyncio
import os
import jwt
from fastapi.responses import JSONResponse
from fastapi import FastAPI
from a2a.server.routes import add_a2a_routes_to_fastapi, create_agent_card_routes, create_jsonrpc_routes
from a2a.types import AgentInterface
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import AgentCard, AgentCapabilities, AgentSkill

from SimAssistantExecutor import SimAssistantExecutor
from fastapi.middleware.cors import CORSMiddleware

if __name__ == "__main__":

    agent_skill = AgentSkill(
        id="sim_activation_skill",
        name="SIM Activation",
        description="Activate or deactivate SIM cards",
        tags=["SIM", "Activation", "Telco"]
    )

    agent_capabilities = AgentCapabilities(
        streaming=False
    )

    agent_card = AgentCard(
        name="SimAssistant",
        description="Activate Australian SIMs using MCP-backed tools",
        version="1.0",
        supported_interfaces=[AgentInterface(url="http://localhost:9000/", protocol_binding="JSONRPC", protocol_version="1.0")],
        default_input_modes=["text"],
        default_output_modes=["text"],
        skills=[agent_skill],
        capabilities=agent_capabilities
    )

    request_handler = DefaultRequestHandler(
        agent_card=agent_card,
        agent_executor=SimAssistantExecutor(),
        task_store=InMemoryTaskStore()
    )

    server = FastAPI()
    add_a2a_routes_to_fastapi(
        server,
        agent_card_routes=create_agent_card_routes(agent_card),
        jsonrpc_routes=create_jsonrpc_routes(request_handler, rpc_url="/"),
    )

    audience = os.environ["GOOGLE_CLIENT_ID"]
    keys = jwt.PyJWKClient("https://www.googleapis.com/oauth2/v3/certs", timeout=5)

    def verify(token):
        key = keys.get_signing_key_from_jwt(token)
        jwt.decode(token, key.key, algorithms=["RS256"], audience=audience,
                   issuer=["accounts.google.com", "https://accounts.google.com"],
                   options={"require": ["exp", "iat", "sub"]})

    @server.middleware("http")
    async def authenticate(request, call_next):
        if request.method == "POST":
            scheme, _, token = request.headers.get("authorization", "").partition(" ")
            if scheme.lower() != "bearer" or not token:
                return JSONResponse({"error": "Sign in with Google"}, status_code=401)
            try:
                await asyncio.to_thread(verify, token)
            except jwt.PyJWTError:
                return JSONResponse({"error": "Invalid Google ID token"}, status_code=401)
        return await call_next(request)

    server.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:8080"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    import uvicorn
    uvicorn.run(
        server,
        host="127.0.0.1",
        port=9000
    )
