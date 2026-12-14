def collect_event(event_name,log_stream=None):
    if log_stream is None:
        log_stream = []
    log_stream.append(f"[LOG]: {event_name}")
    return log_stream

print(collect_event("user logged in"))
print(collect_event("file uploaded"))
print(collect_event("user logged out"))
