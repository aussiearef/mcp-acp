import asyncio
from contextlib import asynccontextmanager
import secrets

import httpx
import uvicorn
from fastapi import FastAPI, Request, HTTPException
from google.protobuf.json_format import ParseDict
from a2a.types import StreamResponse, TaskPushNotificationConfig, SendMessageRequest, SendMessageConfiguration, TaskState, Role
from a2a.client import ClientFactory, ClientConfig
from a2a.client.card_resolver import A2ACardResolver
from a2a.helpers.proto_helpers import new_text_message

SERVER_URL = "http://localhost:9999"
CALLBACK_URL = "http://127.0.0.1:8000/notifications"
API_KEY = secrets.token_urlsafe(32)


async def initiate_agent_request():
    await asyncio.sleep(1)
    async with httpx.AsyncClient(timeout=20) as httpx_client:
        resolver = A2ACardResolver(httpx_client=httpx_client, base_url=SERVER_URL)
        agent_card = await resolver.get_agent_card()
        client = ClientFactory(ClientConfig(httpx_client=httpx_client)).create(card=agent_card)
        notification_cfg = TaskPushNotificationConfig(url=CALLBACK_URL, token=API_KEY)
        request = SendMessageRequest(
            message=new_text_message("Execute long task with push.", role=Role.ROLE_USER),
            configuration=SendMessageConfiguration(task_push_notification_config=notification_cfg)
        )
        async for event in client.send_message(request):
            if event.HasField("artifact_update"):
                print("Streamed:", event.artifact_update.artifact.parts[0].text)


@asynccontextmanager
async def lifespan(app):
    async with asyncio.TaskGroup() as group:
        task = group.create_task(initiate_agent_request())
        yield
        task.cancel()


app = FastAPI(lifespan=lifespan)


@app.post("/notifications")
async def handle_push_notification(request: Request):
    if request.headers.get("x-a2a-notification-token") != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorised")

    event = ParseDict(await request.json(), StreamResponse())
    if event.HasField("artifact_update"):
        print("Artifact Received:", event.artifact_update.artifact.name)
    else:
        status = event.task.status if event.HasField("task") else event.status_update.status
        print("Status:", TaskState.Name(status.state))
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
