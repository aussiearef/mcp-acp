import asyncio
from uuid import uuid4

from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.types import (
    Part, Task,
    TaskArtifactUpdateEvent,
    TaskStatusUpdateEvent,
    TaskState,
    TaskStatus,
    Artifact
)

class LongRunningExecutor(AgentExecutor):
    async def execute(
            self,
            context: RequestContext,
            event_queue: EventQueue
    )->None:
        # 1. Read input from context
        user_text=""
        if context.message.parts:
            user_text= context.get_user_input()
        
        # 2. Signal Task Submitted
        await event_queue.enqueue_event(Task(
            id=context.task_id,
            context_id=context.context_id,
            status=TaskStatus(state=TaskState.TASK_STATE_SUBMITTED),
            history=[context.message],
        ))

        # 3. Simulate work with status and artifact updates
        for i in range (1,4):
                await event_queue.enqueue_event(TaskStatusUpdateEvent(
                task_id= context.task_id,
                context_id= context.context_id,
                status=TaskStatus(state= TaskState.TASK_STATE_WORKING),
                metadata={"info" : "Working..."}
             ))

                await asyncio.sleep(2) # Long running work

                artifact_parts = [Part(text='This is part of the result')]
                artifact = Artifact(artifact_id= uuid4().hex , name="Artifact", description="Partial Result", parts=artifact_parts)

                await event_queue.enqueue_event(TaskArtifactUpdateEvent(
                    task_id= context.task_id,
                    context_id=context.context_id,
                    artifact=artifact

                ))
        
        # 5. Signal Task Completed
        await event_queue.enqueue_event(TaskStatusUpdateEvent(
            task_id= context.task_id,
            context_id= context.context_id,
            status=TaskStatus(state= TaskState.TASK_STATE_COMPLETED),
            metadata={"info" : "Completed..."}
        ))

    async def cancel(self, context:RequestContext, event_queue:EventQueue) -> None:
         raise NotImplementedError("Cancellation is not supported.")



