import os
import uvicorn
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource

from fastapi import FastAPI
from a2a.server.routes import add_a2a_routes_to_fastapi, create_agent_card_routes, create_jsonrpc_routes
from a2a.types import AgentInterface
from a2a.server.request_handlers import DefaultRequestHandler
from RedisTaskStore import RedisTaskStore # Just for demo
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import AgentCard, AgentCapabilities, AgentSkill
from executor import HelloWorldAgentExecutor

# --- Setup OpenTelemetry Tracing ---

# Define the service name for Jaeger
resource = Resource.create({"service.name": "a2a-helloworld-service"})

# 1. Setup the Span Exporter (OTLP/HTTP for Jaeger)
span_exporter = OTLPSpanExporter(endpoint=os.getenv("OTEL_EXPORTER_OTLP_TRACES_ENDPOINT", "http://127.0.0.1:4318/v1/traces")) # change to correct url

# 2. Setup the Batch Processor (efficiently sends spans in background)
span_processor = BatchSpanProcessor(span_exporter)

# 3. Setup the Provider and bind it globally
provider = TracerProvider(resource=resource)
provider.add_span_processor(span_processor)
trace.set_tracer_provider(provider)

# 4. Get a tracer instance
tracer = trace.get_tracer(__name__)

# --- End Setup OpenTelemetry ---

if __name__ == "__main__":
    agent_skill = AgentSkill(
        id="say_hello_skill",
        name="Hello Skill",
        description="I can say hello",
        tags=["Hello", "World"]
    )

    agent_card = AgentCard(
        name="Basic Server Agent (HelloWorld)",
        description="A2A Agent with Distributed Tracing",
        version="1.0",
        supported_interfaces=[AgentInterface(url="http://localhost:9999/", protocol_binding="JSONRPC", protocol_version="1.0")],
        default_input_modes=["text"],
        default_output_modes=["text"],
        skills=[agent_skill],
        capabilities=AgentCapabilities(streaming=False)
    )

    # Note: Switching between stores for the lecture demo
    # redis_task_store = RedisTaskStore("redis://localhost:6379/0")
    
    request_handler = DefaultRequestHandler(
        agent_card=agent_card,
        agent_executor=HelloWorldAgentExecutor(),
        task_store=InMemoryTaskStore()
    )

    from contextlib import asynccontextmanager

    @asynccontextmanager
    async def lifespan(app):
        try:
            yield
        finally:
            provider.shutdown()

    server = FastAPI(lifespan=lifespan)
    add_a2a_routes_to_fastapi(
        server,
        agent_card_routes=create_agent_card_routes(agent_card),
        jsonrpc_routes=create_jsonrpc_routes(request_handler, rpc_url="/"),
    )

    app = server

    # Middleware to capture a span for every incoming request
    @app.middleware("http")
    async def a2a_tracing_middleware(request, call_next):
        # Start the span
        with tracer.start_as_current_span(
            f"A2A {request.method} {request.url.path}",
            attributes={
                "http.method": request.method,
                "http.url": request.url.path
            }
        ) as span:
            response = await call_next(request)
            # Tag the span with the result status
            span.set_attribute("http.status_code", response.status_code)
            return response
    
    uvicorn.run(app, host="127.0.0.1", port=9999)