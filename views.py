# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from event_bus.bus import EventBus
from event_bus.events import Event

class OrderAPIView(APIView):

    def post(self, request):
        order_id = 123  # simulate create
        EventBus.publish(
            Event("ORDER_CREATED", {"order_id": order_id})
        )
        return Response({"status": "order created"})
