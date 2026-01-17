# event_bus/subscribers.py

def send_email(payload):
    print("Email sent:", payload)

def update_cache(payload):
    print("Cache updated:", payload)
