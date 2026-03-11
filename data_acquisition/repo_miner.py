import os
import subprocess
import pandas as pd

class RepoMiner:

    def __init__(self, repo_path):
        self.repo_path = repo_path

    def extract_loc(self):

        data = []

        for root, dirs, files in os.walk(self.repo_path):

            for file in files:

                if file.endswith(".py"):

                    path = os.path.join(root, file)

                    try:
                        with open(path, "r", encoding="utf8") as f:
                            loc = len(f.readlines())

                        data.append({
                            "Module": file,
                            "LOC": loc
                        })

                    except:
                        continue

        return pd.DataFrame(data)


    def extract_complexity(self):

        result = subprocess.run(
            ["radon", "cc", "-j", self.repo_path],
            capture_output=True,
            text=True
        )

        import json
        complexity_data = json.loads(result.stdout)

        rows = []

        for file, functions in complexity_data.items():

            total_complexity = sum(f["complexity"] for f in functions)

            rows.append({
                "Module": os.path.basename(file),
                "Complexity": total_complexity
            })

        return pd.DataFrame(rows)