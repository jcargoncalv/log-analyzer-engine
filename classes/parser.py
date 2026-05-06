import re
from datetime import datetime

LOG_PATTERN = re.compile(
        r'(?P<timestamp>\S+ \S+)\s+(?P<level>\S+)\s+(?P<event>\S+)\s*(?P<data>.*)'
    )

class Parser():

    def __init__(self, log_pattern = LOG_PATTERN):
        self.log_pattern = log_pattern

    def parse_line(self, line):
        match = self.log_pattern.match(line)
        if not match:
            return None

        d = match.groupdict()

        return {
            "timestamp": datetime.strptime(d["timestamp"], "%Y-%m-%d %H:%M:%S"),
            "level": d["level"],
            "event": d["event"],
            "raw_data": d["data"]
        }

    def parse_file(self, path="."):
        events = []
        with open(path) as f:
            for line in f:
                parsed = self.parse_line(line.strip())
                if parsed:
                    events.append(parsed)
        return events