import asyncio

from fastapi import APIRouter
from sse_starlette.sse import EventSourceResponse

router = APIRouter(prefix="/events",tags=["SSE Events"])

async def event_generator():

    count = 1

    while True:

        ticket_data = {
            "ticket_id": 101,
            "status": "In Progress",
            "message": "Your ticket has been assigned to an agent"
        }

        yield {
            "event": "ticket_update",
            "id": str(count),
            "data": ticket_data
        }

        count += 1

        await asyncio.sleep(2)

@router.get("/stream")
async def stream_events():
    return EventSourceResponse(event_generator())


