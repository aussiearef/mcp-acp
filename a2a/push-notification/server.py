from contextlib import asynccontextmanager
import httpx
from a2a.server.tasks import BasePushNotificationSender, InMemoryPushNotificationConfigStore
from fastapi import FastAPI
from a2a.server.routes import add_a2a_routes_to_fastapi, create_agent_card_routes, create_jsonrpc_routes
from a2a.types import AgentInterface
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import AgentCard, AgentCapabilities, AgentSkill
from PushExecutor import PushExecutor

if __name__=="__main__":
    agent_skill= AgentSkill(
        id="long_running_skill",
        name="SES Skill",
        description="I demonstrate SES lifecycle events",
        tags=["SES" , "Task"]
    )

    agent_capability = AgentCapabilities(streaming=True, push_notifications=True)

    agent_card = AgentCard(
        name="Simple Event Schema (SES) Demo Server",
        description="Streams task status and three partial results.",
        version="1.0",
        supported_interfaces=[AgentInterface(url="http://localhost:9999/", protocol_binding="JSONRPC", protocol_version="1.0")],
        skills=[agent_skill],
        capabilities=agent_capability,
        default_input_modes=["text"],
        default_output_modes=["text"]
    )

    async def local_callback(url: str) -> bool:
        return url == "http://127.0.0.1:8000/notifications"

    store = InMemoryPushNotificationConfigStore()
    http = httpx.AsyncClient(trust_env=False)

    @asynccontextmanager
    async def lifespan(app):
        async with http:
            yield

    request_handler = DefaultRequestHandler(
        agent_card=agent_card,
        agent_executor=PushExecutor(),
        push_config_store=store,
        push_url_validator=local_callback,
        push_sender=BasePushNotificationSender(http, store, push_url_validator=local_callback),
        task_store= InMemoryTaskStore()
    )

    server = FastAPI(lifespan=lifespan)
    add_a2a_routes_to_fastapi(
        server,
        agent_card_routes=create_agent_card_routes(agent_card),
        jsonrpc_routes=create_jsonrpc_routes(request_handler, rpc_url="/"),
    )

    import uvicorn
    uvicorn.run(server, host="127.0.0.1" , port=9999)