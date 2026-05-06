import re

class Normalizer():

    def __init__(self):
        pass

    def parse_kv(self, data_str):
        pairs = re.findall(r'(\w+)=([\w%_]+)', data_str)
        return {k: v for k, v in pairs}

    def normalize(self, events):
        normalized = []

        for e in events:
            metadata = self.parse_kv(e["raw_data"])

            normalized.append({
                "timestamp": e["timestamp"],
                "level": e["level"],
                "event": e["event"],
                "metadata": metadata
            })

        return normalized