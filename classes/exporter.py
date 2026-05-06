import json

class Exporter():

    def __main__(self):
        pass

    def export_report(self, data, path="output/report.json"):
        with open(path, "w") as f:
            json.dump(data, f, indent=2, default=str)