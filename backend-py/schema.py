import strawberry
from datetime import datetime
from typing import Optional, AsyncGenerator
import asyncio
from threading import Lock

@strawberry.type
class Query:
    @strawberry.field
    def last_ping(self) -> Optional[datetime]:
        return resolver.get_last_ping()

@strawberry.type
class Mutation:
    @strawberry.field
    def ping(self) -> datetime:
        now = datetime.now()
        resolver.update_ping(now)
        return now

@strawberry.type
class Subscription:
    @strawberry.subscription
    async def ping_updated(self) -> AsyncGenerator[datetime, None]:
        queue: asyncio.Queue = asyncio.Queue()
        subscriber_id = id(queue)
        
        resolver.subscribe(subscriber_id, queue)
        
        try:
            while True:
                timestamp = await queue.get()
                yield timestamp
        finally:
            resolver.unsubscribe(subscriber_id)

class Resolver:
    def __init__(self):
        self.last_ping_time: Optional[datetime] = None
        self.subscribers: dict[int, asyncio.Queue] = {}
        self.lock = Lock()
    
    def get_last_ping(self) -> Optional[datetime]:
        with self.lock:
            return self.last_ping_time
    
    def update_ping(self, timestamp: datetime):
        with self.lock:
            self.last_ping_time = timestamp
        
        self._broadcast_ping(timestamp)
    
    def _broadcast_ping(self, timestamp: datetime):
        with self.lock:
            subscribers = list(self.subscribers.values())
        
        for queue in subscribers:
            try:
                queue.put_nowait(timestamp)
            except asyncio.QueueFull:
                pass
    
    def subscribe(self, subscriber_id: int, queue: asyncio.Queue):
        with self.lock:
            self.subscribers[subscriber_id] = queue
    
    def unsubscribe(self, subscriber_id: int):
        with self.lock:
            if subscriber_id in self.subscribers:
                del self.subscribers[subscriber_id]

resolver = Resolver()

schema = strawberry.Schema(
    query=Query,
    mutation=Mutation,
    subscription=Subscription
)
