routing_table = {}

def analyze_route(src, dest):
    route_key = f"{src}->{dest}"

    if route_key not in routing_table:
        routing_table[route_key] = 1
    else:
        routing_table[route_key] += 1

    if routing_table[route_key] > 10:
        return f"[WARNING] Possible routing loop detected: {route_key}"

    return None