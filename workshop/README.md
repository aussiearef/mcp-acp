
# Workshop Instructions
This directory includes a MCP server with two MCP tools, an A2A-compatible AI Agent, and a HTML/Javascript code to simulate a chat bot, where you can activate a SIM (mobile or cell phone) number.

## Setting up
Follow these steps, after creating and activating a Python 3.13 virtual environment in this directory:

1. Sign up with Google.
2. Go to https://console.cloud.google.com/apis/credentials
3. Create a Project, or select an existing Project.

   <img width="413" height="52" alt="image" src="https://github.com/user-attachments/assets/c71bbad5-ca22-45c6-958e-531538fa1920" />
   
4. Click on 'Create credentials' and select 'OAuth client ID'
  
   <img width="543" height="307" alt="image" src="https://github.com/user-attachments/assets/268417d2-5e61-4fce-bee5-5a3f73aaa02c" />

5. Choose **Web application** and add `http://localhost:8080` as an authorised JavaScript origin. This page uses the Google Identity Services callback.
6. Replace the Client ID placeholder in `chat.html` with the public web client ID. Set `GOOGLE_CLIENT_ID` to the same ID in the agent terminal.
7. Run `python -m pip install -r requirements.txt` and `python db_create.py`. Running the seed script again preserves existing statuses.
8. Set `mcp_api_key` to the same private, randomly generated value in both server terminals. Keep it out of the HTML and source code. Start `python number_mcp.py` on port 8000.
9. In the second terminal activate the same environment and set `OPENAI_API_KEY`. Run `python SimAssistantAgent.py` on port 9000. Model requests may incur charges. The default is `gpt-6-luna`. If you set `OPENAI_MODEL`, choose a Chat Completions model supporting reasoning effort “none”.
10. Serve only the chat page. On macOS or Linux run these commands in a third terminal from the workshop directory.

```sh
webdir=$(mktemp -d)
cp chat.html "$webdir/"
python -m http.server 8080 --bind 127.0.0.1 --directory "$webdir"
```

11. Visit `http://localhost:8080/chat.html`, sign in and ask “Please activate my SIM 0498765432”. Repeat to check that it is already active. Refresh and sign in again if the ID token expires. Stop the three servers with Ctrl+C and remove the temporary HTML copy when finished.
12. Optionally run `python agent-client.py` in an interactive terminal. At its hidden prompt, provide a fresh Google ID token issued for the same client ID. Use the browser client if you have no separate token.

## Authentication

The agent verifies the Google ID token signature, issuer, expiry and audience. The browser keeps the token in memory. The MCP server checks the separate `x-api-key` header sent by the agent. Google sign-in does not prove ownership of a phone number. Use this demonstration only on loopback with fictitious data. Each request has fresh memory, so include the phone number in each message. The sample prompt demonstrates activation.

## Optional MCP container

With Docker running, build with `docker build -f member-mcp-dockerfile -t sim-mcp-demo .`. Instead of the local MCP server, run `docker run --rm -e mcp_api_key -p 127.0.0.1:8000:8000 sim-mcp-demo` from a shell with that variable exported. The container starts with its own sample database. Its changes disappear when it is removed.
