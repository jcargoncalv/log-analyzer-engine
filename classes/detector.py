from collections import defaultdict

class Detector():

    def __init__(self):
        pass
    
    def detect_error_spikes(self, events, threshold=2):
        buckets = defaultdict(int)

        for e in events:
            if e["level"] == "ERROR":
                key = e["timestamp"].replace(second=0)
                buckets[key] += 1

        return [
            {"timestamp": str(k), "count": v}
            for k, v in buckets.items()
            if v >= threshold
        ]

    def detect_pattern(self, events, pattern):
        return [e for e in events if pattern in e["event"]]