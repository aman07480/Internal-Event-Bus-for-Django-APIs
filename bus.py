# event_bus/bus.py
from collections import defaultdict

class EventBus:
    _subscribers = defaultdict(list)

    @classmethod
    def subscribe(cls, event_name, handler):
        cls._subscribers[event_name].append(handler)

    @classmethod
    def publish(cls, event):
        for handler in cls._subscribers.get(event.name, []):
            handler(event.payload)
