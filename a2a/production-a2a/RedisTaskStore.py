import redis.asyncio as redis
from a2a.server.context import ServerCallContext
from a2a.server.tasks import TaskStore, InMemoryTaskStore
from a2a.types import Task, ListTasksRequest, ListTasksResponse


class RedisTaskStore(TaskStore):
    def __init__(self, redis_url: str):
        self.client = redis.from_url(redis_url)

    def key(self, context: ServerCallContext):
        return f"tasks:{context.user.user_name}"

    async def save(self, task: Task, context: ServerCallContext) -> None:
        await self.client.hset(self.key(context), task.id, task.SerializeToString())

    async def get(self, task_id: str, context: ServerCallContext) -> Task | None:
        data = await self.client.hget(self.key(context), task_id)
        return Task.FromString(data) if data else None

    async def list(self, params: ListTasksRequest, context: ServerCallContext) -> ListTasksResponse:
        # Small demo dataset. Reuse the SDK's filters and pagination.
        snapshot = InMemoryTaskStore()
        for data in await self.client.hvals(self.key(context)):
            await snapshot.save(Task.FromString(data), context)
        return await snapshot.list(params, context)

    async def delete(self, task_id: str, context: ServerCallContext) -> None:
        await self.client.hdel(self.key(context), task_id)
