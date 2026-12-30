# Mastering MCP and A2A for Smarter AI Agents

![Course Banner](https://img-c.udemycdn.com/course/750x422/6682461_0046_2.jpg)


This GitHub repository belongs to an online course called  
[**Mastering MCP and A2A for Smarter AI Agents**](https://www.udemy.com/course/mcp-and-a2a-ai-agents/?referralCode=796D178806E9010D7917).  

---

## Running the examples

Use Python 3.13. Open a terminal in the example directory, create a fresh environment with `python3.13 -m venv .venv`, activate it (`source .venv/bin/activate` on macOS or Linux), then run `python -m pip install -r requirements.txt`. Activate the same environment in the client terminal. Run one exercise at a time because several use the same ports.

- In `mcp/tool`, `mcp/resource` and `mcp/prompt`, run `fastmcp run server.py` via a stdio host. Waiting for input is normal. In the Claude Desktop configuration example, replace the absolute path placeholders with the executable in the tool environment and the full path to `mcp/tool/server.py`. Weather needs a separate installation of `mcp_weather_server`. Remove that entry if you only use Greetings.
- In `mcp/client` and `mcp/streamable-http`, run `python server.py` followed by `python http-client.py` in another terminal. For the Redis variation run `python server-with-redis.py` instead, with Redis on loopback port 6379 or set `REDIS_PORT`. The first name is retained per session for up to an hour.
- In `mcp/mcp-auth`, configure a dedicated Auth0-compatible API with RS256 and a machine-to-machine application authorised for it. Set `OAUTH_ISSUER` to your trusted HTTPS issuer including its trailing slash, and `AUDIENCE` to that API identifier in both terminals. Set `CLIENT_ID` and `CLIENT_SECRET` only in the client terminal. Use the same commands as the HTTP example. Never paste secrets into source files.
- In `mcp/sampling`, run `python server.py` and then `python client.py` with `OPENAI_API_KEY` set in the client terminal. Enter a topic. This sends the prompt to OpenAI and may incur charges. Use only the trusted local server. Lab 2 demonstrates sampling without a paid call.
- In each `labs` directory, open the notebook with a fresh Python 3.13 Jupyter kernel and run all cells, including the final shutdown cell.
- In each `a2a` example run `python server.py` on port 9999, then `python client.py` where supplied. The push client also listens on 8000. Stop it after completion with Ctrl+C. For long-running, use a streaming A2A 1.0 JSON-RPC client against `http://localhost:9999/`. See the [test guide](_review/REPRODUCTION-GUIDE.md) for a runnable example. For production tracing, run the Jaeger command in `docker.txt` first. The default store is in memory.
- In `agent-skills`, run `python agent-skill.py` to inspect the SIM workflow. For registration, call `create_agent(client, gateway_url)` with a configured Claude chat client compatible with Microsoft Agent Framework and a trusted test gateway. The enterprise services are placeholders.
- Follow the [workshop instructions](workshop/README.md) for the complete SIM exercise. Use sample data only.

See [course update notes](_review/STUDENT-CHANGELOG.md) for differences from the videos.

## Topics Covered in the Course

### Section 1: Introduction
- ** Introduction *(Preview enabled)*
- ** What is an AI Agent *(Preview enabled)*
- ** What is MCP *(Preview enabled)*
- ** What is ACP
- ** Why are ACP and MCP Related?
- ** Demonstration of Weather MCP in Claude Desktop *(Preview enabled)*

### Section 2: Deep Dive into Model Context Protocol (MCP)
- ** MCP Architecture: The Host  
- ** MCP Architecture: The Client  
- ** MCP Architecture: The Server  
- ** The Underlying Protocols of MCP  
- ** MCP in Action with Claude Desktop  

### Section 3: Coding MCP Servers and Clients for Developers
- ** Setting Up Your Coding Environment  
- ** Coding an MCP Server Tool with Python  
- ** Coding MCP Server Resource with Python  
- ** Coding MCP Server Prompt with Python  
- ** Loading MCP Server into Claude Desktop  
- ** Streamable HTTP Transport in MCP Servers  
- ** Production-grade Deployment and Stateful MCP Servers  
- ** Developing MCP Clients  
- ** Securing HTTP MCP Servers and Clients with OAuth 2.0  
- ** Sampling in MCP  

### Section 4: Deep Dive into Google A2A (Agent to Agent) Protocol
- ** Coding a basic A2A AI server agent.
- ** Coding a basic A2A AI client agent.
- ** Coding a long-running A2A server agent.
- ** Coding a client to receive Server-Sent Events (SSE).
- ** Coding push notifications in A2A

### Section 6: Workshop! Building a SIM Activation AI Chatbot (Telco Usecase)
- ** Developing MCP tools.
- ** Developing A2A AI Agent.
- ** Invoking A2A AI Agent from Javascript.
- ** Securing A2A AI Agent with Google (OAuth)

### Section 7: Workshop! Agent Skills
- ** What are Agent Skills and how are they different to Tools.
- ** Example of an Agent Skill.

### Section 8: MCP Gateways
- ** What are MCP Gateways.
- ** Commercial options for MCP Gateway

### Section 9: Course Wrap-Up
- ** Ethical Considerations of MCP  

---

## Enroll Now  
If you have not enrolled yet, use the link below to join the course and put yourself at the forefront of AI:  

👉 [Enroll in Mastering MCP and A2A in AI Agents](https://www.udemy.com/course/mcp-and-a2a-ai-agents/?referralCode=796D178806E9010D7917)
