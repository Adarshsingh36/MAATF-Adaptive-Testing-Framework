import requests
import pandas as pd

class IssueMiner:

    def __init__(self, repo_name):
        self.repo_name = repo_name


    def extract_bug_counts(self):

        url = f"https://api.github.com/repos/{self.repo_name}/issues"

        params = {
            "state": "closed",
            "labels": "bug"
        }

        r = requests.get(url, params=params)

        issues = r.json()

        modules = {}

        for issue in issues:

            title = issue.get("title","")

            # naive mapping example
            if ".py" in title:

                module = title.split(".py")[0] + ".py"

                modules[module] = modules.get(module,0)+1

        rows = []

        for m,v in modules.items():

            rows.append({
                "Module": m,
                "PastDefects": v
            })

        return pd.DataFrame(rows)