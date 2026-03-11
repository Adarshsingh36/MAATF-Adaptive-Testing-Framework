import numpy as np
import pandas as pd
import time


class AdaptiveEngine:

    def __init__(self):

        # history of testing cycles
        self.history = []

        # adaptive thresholds
        self.high_threshold = 0.7
        self.medium_threshold = 0.4


    # ==========================================
    # RECORD EXECUTION CYCLE
    # ==========================================

    def record_cycle(self, cycle_data):

        """
        Store results from each testing cycle
        """

        self.history.append(cycle_data)


    # ==========================================
    # UPDATE DATASET WITH NEW DEFECTS
    # ==========================================

    def update_dataset(self, dataset, detected_modules):

        dataset = dataset.copy()

        if "Module" not in dataset.columns:
            return dataset

        for module in detected_modules:

            mask = dataset["Module"] == module

            if mask.any():

                dataset.loc[mask, "CurrentDefect"] = 1

                # update past defect signal
                if "PastDefects" in dataset.columns:
                    dataset.loc[mask, "PastDefects"] += 1

        return dataset


    # ==========================================
    # MODEL RETRAINING
    # ==========================================

    def retrain_model(self, model, X, y):

        print("\n===== ADAPTIVE MODEL RETRAINING =====")

        model.fit(X, y)

        print("Model updated using new testing data.\n")

        return model


    # ==========================================
    # THRESHOLD RECALIBRATION
    # ==========================================

    def recalibrate_thresholds(self, df):

        """
        Update risk thresholds dynamically
        """

        if "CRI" not in df.columns:
            return self.high_threshold, self.medium_threshold

        high = df["CRI"].quantile(0.8)
        medium = df["CRI"].quantile(0.5)

        self.high_threshold = high
        self.medium_threshold = medium

        print("\n===== THRESHOLD UPDATE =====")
        print(f"High Risk Threshold: {high:.3f}")
        print(f"Medium Risk Threshold: {medium:.3f}")
        print("============================\n")

        return high, medium


    # ==========================================
    # STRATEGY REFINEMENT
    # ==========================================

    def refine_strategy(self, strategy_results):

        """
        Choose best strategy based on cost efficiency
        """

        best_strategy = None
        best_score = -1

        for name, metrics in strategy_results.items():

            if metrics is None:
                continue

            score = metrics["CostEfficiency"]

            if score > best_score:
                best_score = score
                best_strategy = name

        print("\n===== ADAPTIVE STRATEGY =====")
        print(f"Selected Strategy: {best_strategy}")
        print(f"Score: {best_score:.4f}")
        print("=============================\n")

        return best_strategy


    # ==========================================
    # APPLY SELECTED STRATEGY
    # ==========================================

    def apply_selected_strategy(self, df, strategy_name):

        df = df.copy()

        if strategy_name == "risk_based":

            ranked_df = df.sort_values(by="CRI", ascending=False)

        elif strategy_name == "coverage_based" and "Coverage" in df.columns:

            ranked_df = df.sort_values(by="Coverage", ascending=True)

        elif strategy_name == "hybrid" and "Coverage" in df.columns:

            df["HybridScore"] = 0.5 * df["CRI"] + 0.5 * (1 - df["Coverage"])

            ranked_df = df.sort_values(by="HybridScore", ascending=False)

        elif strategy_name == "random":

            ranked_df = df.sample(frac=1, random_state=42)

        else:

            ranked_df = df.sort_values(by="CRI", ascending=False)

        return ranked_df


    # ==========================================
    # BUDGET SIMULATION
    # ==========================================

    def simulate_budget(self, df, strategy_column, budgets):

        results = {}

        df_sorted = df.sort_values(by=strategy_column, ascending=False)

        total_modules = len(df)

        for budget in budgets:

            top_k = max(1, int(total_modules * budget))

            selected = df_sorted.head(top_k)

            defects_found = selected["ActualDefect"].sum()

            results[budget] = {
                "modules_tested": top_k,
                "defects_found": defects_found
            }

            print(f"\nBudget {int(budget*100)}%:")
            print(f"Modules tested: {top_k}")
            print(f"Defects found: {defects_found}")

        return results


    # ==========================================
    # REAL TIME EXECUTION BUDGET
    # ==========================================

    def simulate_real_budget(self, test_runner, time_budget):

        print("\n===== REAL-TIME TEST BUDGET =====")

        start = time.time()
        tests_run = 0

        while True:

            if time.time() - start > time_budget:
                break

            test_runner.run_next_test()
            tests_run += 1

        print(f"Time Budget: {time_budget}s")
        print(f"Tests Executed: {tests_run}")

        return tests_run