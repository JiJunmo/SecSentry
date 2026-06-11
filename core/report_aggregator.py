import json
from datetime import datetime

class ReportAggregator:
    """
    Aggregates findings into a markdown report.
    Reuses the structure from harmonySecAnalyzer.
    """
    def __init__(self, output_dir: str = "./reports"):
        self.output_dir = output_dir

    def generate_report(self, vulnerabilities: list):
        print(f"[ReportAggregator] Generating report with {len(vulnerabilities)} vulnerabilities...")
        # Write to audit-report.md
        pass
