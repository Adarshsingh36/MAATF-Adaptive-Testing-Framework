import numpy as np
import pandas as pd


class StrategyEngine:

    def __init__(self, top_percent=0.3):
        self.top_percent = top_percent


    # ==========================================
    # MAIN EVALUATION
    # ==========================================

    def evaluate_strategies(self, X_test, y_test, probs):

        df = X_test.copy()

        df["ActualDefect"] = y_test.values
        df["ML_Prob"] = probs

        total_defects = df["ActualDefect"].sum()

        print("\n===== STRATEGY EVALUATION =====")

        results = {}

        # ---------------------------------
        # CRI / ML-Based Ranking
        # ---------------------------------

        ranking_column = "CRI" if "CRI" in df.columns else "ML_Prob"

        results["risk_based"] = self._compute_metrics(
            df.sort_values(by=ranking_column, ascending=False),
            total_defects,
            "Risk-Based Strategy"
        )

        # ---------------------------------
        # RANDOM STRATEGY
        # ---------------------------------

        random_df = df.sample(frac=1, random_state=42)

        results["random"] = self._compute_metrics(
            random_df,
            total_defects,
            "Random Strategy"
        )

        # ---------------------------------
        # COVERAGE STRATEGY
        # ---------------------------------

        if "Coverage" in df.columns:

            coverage_df = df.sort_values(by="Coverage", ascending=True)

            results["coverage_based"] = self._compute_metrics(
                coverage_df,
                total_defects,
                "Coverage-Based Strategy"
            )

            # ---------------------------------
            # HYBRID STRATEGY
            # ---------------------------------

            df["HybridScore"] = 0.5 * df["ML_Prob"] + 0.5 * (1 - df["Coverage"])

            hybrid_df = df.sort_values(by="HybridScore", ascending=False)

            results["hybrid"] = self._compute_metrics(
                hybrid_df,
                total_defects,
                "Hybrid Strategy (ML + Coverage)"
            )

        else:

            results["coverage_based"] = None
            results["hybrid"] = None

            print("Coverage column not found → skipping coverage & hybrid.")

        print("================================\n")

        return results


    # ==========================================
    # METRICS CALCULATION
    # ==========================================

    def _compute_metrics(self, ranked_df, total_defects, label):

        top_k = max(1, int(len(ranked_df) * self.top_percent))

        selected = ranked_df.head(top_k)

        detected = selected["ActualDefect"].sum()

        # DRE
        dre = detected / total_defects if total_defects > 0 else 0

        # Cost proxy
        cost = len(selected)

        # Cost efficiency
        cost_efficiency = detected / cost if cost > 0 else 0

        print(f"{label}:")
        print(f"  Top {int(self.top_percent*100)}% Modules Selected")
        print(f"  Defects Detected: {detected}/{total_defects}")
        print(f"  DRE: {dre:.4f}")
        print(f"  Cost (modules tested): {cost}")
        print(f"  Cost-Efficiency: {cost_efficiency:.4f}\n")

        return {
            "DRE": dre,
            "Cost": cost,
            "CostEfficiency": cost_efficiency
        }