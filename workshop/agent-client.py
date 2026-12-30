import asyncio
from getpass import getpass
import httpx
from a2a.client import ClientFactory, ClientConfig
from a2a.client.card_resolver import A2ACardResolver
from a2a.helpers.proto_helpers import new_text_message
from a2a.types import Role, SendMessageRequest


async def example() -> None:
    number = "0498765432"
    token = getpass("Google ID token for the workshop client ID: ")
    async with httpx.AsyncClient(timeout=90) as http:
        card = await A2ACardResolver(http, "http://localhost:9000").get_agent_card()
        if card.supported_interfaces[0].url != "http://localhost:9000/":
            raise ValueError("Unexpected workshop agent URL")
        http.headers["Authorization"] = f"Bearer {token}"
        client = ClientFactory(ClientConfig(httpx_client=http)).create(card=card)
        message = new_text_message(f"Please activate my sim card .  My mobile number is {number}", role=Role.ROLE_USER)
        async for event in client.send_message(SendMessageRequest(message=message)):
            print(event.message.parts[0].text)


if __name__ == "__main__":
    asyncio.run(example())
