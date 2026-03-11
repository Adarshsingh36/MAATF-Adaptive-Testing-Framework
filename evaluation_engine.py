# evaluation_engine.py

import numpy as np
from scipy.stats import wilcoxon

class EvaluationEngine:

    def compare_strategies(self, ml_scores, random_scores, coverage_scores=None):

        print("\n===== STATISTICAL SIGNIFICANCE TEST =====")

        # ML vs Random
        stat, p = wilcoxon(ml_scores, random_scores)
        print("ML vs Random:")
        print(f"  p-value = {p:.5f}")
        self._interpret(p)

        # ML vs Coverage (if available)
        if coverage_scores is not None:
            stat, p = wilcoxon(ml_scores, coverage_scores)
            print("\nML vs Coverage:")
            print(f"  p-value = {p:.5f}")
            self._interpret(p)

        print("=========================================\n")

    def _interpret(self, p):
        if p < 0.05:
            print("  Result: Statistically Significant Improvement ✔")
        else:
            print("  Result: Not Statistically Significant")