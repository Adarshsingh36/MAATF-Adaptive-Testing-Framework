import subprocess
import pandas as pd

class CommitMiner:

    def __init__(self, repo_path):
        self.repo_path = repo_path


    def extract_churn(self):

        command = [
            "git",
            "-C",
            self.repo_path,
            "log",
            "--numstat",
            "--pretty=format:"
        ]

        result = subprocess.run(command, capture_output=True, text=True)

        churn = {}

        for line in result.stdout.split("\n"):

            parts = line.split()

            if len(parts) == 3:

                added = parts[0]
                deleted = parts[1]
                file = parts[2]

                if added.isdigit() and deleted.isdigit():

                    total = int(added) + int(deleted)

                    churn[file] = churn.get(file, 0) + total

        data = []

        for file, c in churn.items():

            data.append({
                "Module": file.split("/")[-1],
                "Churn": c
            })

        return pd.DataFrame(data)