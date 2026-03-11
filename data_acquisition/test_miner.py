import json
import pandas as pd

class TestMiner:
    def __init__(self, coverage_file="coverage.json"):
        self.coverage_file = coverage_file


    def extract_coverage(self):

        with open(self.coverage_file) as f:
            data = json.load(f)

        rows = []

        for file, info in data["files"].items():

            coverage = info["summary"]["percent_covered"]

            rows.append({
                "Module": file.split("/")[-1],
                "Coverage": coverage / 100
            })

        return pd.DataFrame(rows)