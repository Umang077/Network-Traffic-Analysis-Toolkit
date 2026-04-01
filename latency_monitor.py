import time

latency_tracker = {}

def track_latency(src, dest):
    key = f"{src}->{dest}"

    if key not in latency_tracker:
        latency_tracker[key] = time.time()
        return None

    latency = time.time() - latency_tracker[key]
    latency_tracker.pop(key)

    return latency