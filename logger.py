from datetime import datetime

event_count = 0

def log_event(event):
    global event_count
    event_count += 1

    with open("report.txt", "a") as f:
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{time} - {event}\n")

def get_event_count():
    return event_count