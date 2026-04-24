import time

def trace(event: str, data=None):
    print(f"[TRACE] {event} | {data} | {time.time()}")