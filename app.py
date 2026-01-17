# event_bus/apps.py
from django.apps import AppConfig
from event_bus.bus import EventBus
from event_bus.subscribers import send_email, update_cache

class EventBusConfig(AppConfig):
    name = "event_bus"

    def ready(self):
        EventBus.subscribe("ORDER_CREATED", send_email)
        EventBus.subscribe("ORDER_CREATED", update_cache)
