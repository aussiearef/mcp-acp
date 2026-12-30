# Mastering MCP and A2A for Smarter AI Agents

![Course Banner](https://udemy-image-web-upload.s3.amazonaws.com/cropped_image_189853b2-041a-11f2-8025-ba5d0962893f.png)

This GitHub repository contains the source code and practical exercises for the online course [Mastering MCP and A2A for Smarter AI Agents](https://www.udemy.com/course/mcp-and-a2a-ai-agents/?referralCode=796D178806E9010D7917).

## Running the Examples

### Prerequisites

Use Python 3.13. Each example is an independent project and should be run in its own virtual environment.

Open a terminal in the relevant example directory and create a virtual environment.

```bash
python3.13 -m venv .venv
```

Activate the virtual environment on macOS or Linux.

```bash
source .venv/bin/activate
```

Install the required dependencies.

```bash
python -m pip install -r requirements.txt
```

Activate the same virtual environment in the client terminal.

> [!IMPORTANT]
> Run one exercise at a time because several examples use the same network ports.

### MCP Tools, Resources and Prompts

Applicable directories:

- `mcp/tool`
- `mcp/resource`
- `mcp/prompt`

Run the server through a stdio host using the following command.

```bash
fastmcp run server.py
```

Waiting for input is normal when using stdio transport.

In the Claude Desktop configuration example, replace the absolute path placeholders with the executable in the tool's virtual environment and the full path to `mcp/tool/server.py`.

The Weather example requires a separate installation of `mcp_weather_server`. Remove that configuration entry if you are only using the Greetings example.

### MCP Clients and Streamable HTTP

Applicable directories:

- `mcp/client`
- `mcp/streamable-http`

Start the server in the first terminal.

```bash
python server.py
```

Run the client in another terminal.

```bash
python http-client.py
```

For the Redis variation, start the server using the following command instead.

```bash
python server-with-redis.py
```

Redis must be available on the loopback interface using port `6379`, or you can specify an alternative port using the `REDIS_PORT` environment variable.

The first name is retained for each session for up to one hour.

### MCP Authentication with OAuth 2.0

Directory: `mcp/mcp-auth`

Configure a dedicated Auth0-compatible API using RS256 and a machine-to-machine application authorised to access it.

Configure the following environment variables.

| Environment variable | Description | Required in |
|---|---|---|
| `OAUTH_ISSUER` | Trusted HTTPS issuer URL, including the trailing slash | Server and client |
| `AUDIENCE` | API identifier | Server and client |
| `CLIENT_ID` | Application client ID | Client only |
| `CLIENT_SECRET` | Application client secret | Client only |

Start the server.

```bash
python server.py
```

Run the client in another terminal.

```bash
python http-client.py
```

> [!WARNING]
> Never hardcode credentials or paste secrets into source files.

### MCP Sampling

Directory: `mcp/sampling`

Start the server.

```bash
python server.py
```

Set the `OPENAI_API_KEY` environment variable in the client terminal and run the client.

```bash
python client.py
```

Enter a topic when prompted.

> [!CAUTION]
> This example sends a prompt to OpenAI and may incur charges. Use only the trusted local server.

Lab 2 demonstrates sampling without making a paid API call.

### Practical Labs

In each `labs` directory:

1. Open the Jupyter notebook.
2. Select a fresh Python 3.13 Jupyter kernel.
3. Run all notebook cells in sequence.
4. Ensure that you execute the final shutdown cell.

### A2A Examples

In each `a2a` example directory, start the server.

```bash
python server.py
```

The server listens on port `9999`.

Where a client is supplied, run it in another terminal.

```bash
python client.py
```

Additional considerations:

- The push notification client also listens on port `8000`. Stop it after completion using `Ctrl+C`.
- For the long-running example, use a streaming A2A 1.0 JSON-RPC client against `http://localhost:9999/`.
- See the [Test and Reproduction Guide](_review/REPRODUCTION-GUIDE.md) for a runnable example.
- For production tracing, run the Jaeger command provided in `docker.txt` before starting the example.
- The default storage mechanism is in memory.

### Agent Skills

Directory: `agent-skills`

Run the following command to inspect the SIM activation workflow.

```bash
python agent-skill.py
```

For agent registration, call `create_agent(client, gateway_url)` using a configured Claude chat client compatible with Microsoft Agent Framework and a trusted test gateway.

The enterprise services used in this example are placeholders.

### SIM Activation Workshop

Follow the [Workshop Instructions](workshop/README.md) to complete the SIM activation exercise.

Use sample data only.

## Course Source Code Updates

MCP and A2A are rapidly evolving technologies. Their Python SDKs continue to receive improvements, new functionality and API changes.

As a result, you may notice some differences between the source code demonstrated in the recorded lectures and the updated examples in this repository.

Please refer to the [Course Update Notes](_review/STUDENT-CHANGELOG.md) for details about these changes.

## Topics Covered in the Course

### Section 1: Introduction

- Introduction *(Preview enabled)*
- What Is an AI Agent? *(Preview enabled)*
- What Is MCP? *(Preview enabled)*
- What Is ACP?
- Why Are ACP and MCP Related?
- Demonstration of Weather MCP in Claude Desktop *(Preview enabled)*

### Section 2: Deep Dive into Model Context Protocol (MCP)

- MCP Architecture: The Host
- MCP Architecture: The Client
- MCP Architecture: The Server
- The Underlying Protocols of MCP
- MCP in Action with Claude Desktop

### Section 3: Coding MCP Servers and Clients for Developers

- Setting Up Your Coding Environment
- Coding an MCP Server Tool with Python
- Coding an MCP Server Resource with Python
- Coding an MCP Server Prompt with Python
- Loading an MCP Server into Claude Desktop
- Streamable HTTP Transport in MCP Servers
- Production-Grade Deployment and Stateful MCP Servers
- Developing MCP Clients
- Securing HTTP MCP Servers and Clients with OAuth 2.0
- Sampling in MCP

### Section 4: Deep Dive into Google's Agent2Agent (A2A) Protocol

- Coding a Basic A2A Server Agent
- Coding a Basic A2A Client Agent
- Coding a Long-Running A2A Server Agent
- Coding a Client to Receive Server-Sent Events (SSE)
- Implementing Push Notifications in A2A

### Section 6: Workshop – Building a SIM Activation AI Chatbot (Telecommunications Use Case)

- Developing MCP Tools
- Developing an A2A AI Agent
- Invoking an A2A AI Agent from JavaScript
- Securing an A2A AI Agent with Google OAuth

### Section 7: Workshop – Agent Skills

- What Are Agent Skills and How Do They Differ from Tools?
- Implementing an Agent Skill

### Section 8: MCP Gateways

- What Are MCP Gateways?
- Commercial MCP Gateway Solutions

### Section 9: Course Wrap-Up

- Ethical Considerations of MCP

## Enrol Now

If you haven't enrolled yet, join the course and develop the practical skills required to build intelligent, interoperable AI agents using MCP and A2A.

👉 [Enrol in Mastering MCP and A2A for Smarter AI Agents](https://www.udemy.com/course/mcp-and-a2a-ai-agents/?referralCode=796D178806E9010D7917)
