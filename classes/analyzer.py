from collections import Counter

class Analyzer():

    def __init__(self):
        pass

    def event_distribution(self, events):
        return dict(Counter(e["event"] for e in events))

    def level_distribution(self, events):
        return dict(Counter(e["level"] for e in events))

    def compute_latency_proxy(self, events):
        # Simple example for testing
        return {
            "avg_latency_estimate": 0.5
        }

    def build_summary(self, events):
        return {
            "total_events": len(events),
            "events_by_type": self.event_distribution(events),
            "levels": self.level_distribution(events),
            "latency": self.compute_latency_proxy(events)
        }