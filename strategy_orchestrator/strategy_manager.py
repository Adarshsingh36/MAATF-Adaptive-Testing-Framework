import pandas as pd


class StrategyManager:

    def __init__(self):

        self.available_strategies = [
            "risk_based",
            "coverage_based",
            "random",
            "hybrid"
        ]


    # ---------------------------------
    # SELECT BEST STRATEGY
    # ---------------------------------

    def select_strategy(self, metrics):

        best_strategy = None
        best_score = -1

        for name, values in metrics.items():

            if values is None:
                continue

            score = values["CostEfficiency"]

            if score > best_score:

                best_score = score
                best_strategy = name

        print("\n===== STRATEGY SELECTION =====")
        print(f"Selected Strategy: {best_strategy}")
        print("==============================\n")

        return best_strategy


    # ---------------------------------
    # APPLY STRATEGY
    # ---------------------------------

    def apply(self, df, strategy):

        df = df.copy()

        if strategy == "risk_based":

            ranked = df.sort_values(by="CRI", ascending=False)

        elif strategy == "coverage_based":

            ranked = df.sort_values(by="Coverage", ascending=True)

        elif strategy == "random":

            ranked = df.sample(frac=1, random_state=42)

        elif strategy == "hybrid":

            df["HybridScore"] = 0.5 * df["CRI"] + 0.5 * (1 - df["Coverage"])

            ranked = df.sort_values(by="HybridScore", ascending=False)

        else:

            ranked = df

        return ranked