from datetime import datetime

LOG_FILE = "network_log.txt"


def log_event(message):
    with open(LOG_FILE, "a") as file:
        file.write(
            f"{datetime.now()} | {message}\n"
        )