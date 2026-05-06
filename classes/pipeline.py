from classes.parser import Parser
from classes.normalizer import Normalizer
from classes.analyzer import Analyzer
from classes.detector import Detector
from classes.exporter import Exporter

class Pipeline():

    def __init__(self):
        self.parser = Parser()
        self.normalizer = Normalizer()
        self.analyzer = Analyzer()
        self.detector = Detector()
        self.exporter = Exporter()

    def run(self, input_path, output_path):
        raw = self.parser.parse_file(input_path)
        normalized = self.normalizer.normalize(raw)

        summary = self.analyzer.build_summary(normalized)
        spikes = self.detector.detect_error_spikes(normalized)

        report = {
            "summary": summary,
            "anomalies": {
                "error_spikes": spikes
            }
        }

        self.exporter.export_report(report, output_path)

