import numpy as np


class RiskWeightOptimizer:

    def optimize(self, df):

        print("\n===== OPTIMIZING RISK WEIGHTS =====")

        best_weights = (0.3, 0.3, 0.4)
        best_score = -1

        for w_static in np.arange(0.1, 0.6, 0.1):

            for w_dynamic in np.arange(0.1, 0.6, 0.1):

                w_ml = 1 - (w_static + w_dynamic)

                if w_ml <= 0:
                    continue

                score = self.evaluate_weights(df, w_static, w_dynamic, w_ml)

                if score > best_score:

                    best_score = score
                    best_weights = (w_static, w_dynamic, w_ml)

        print("Best Weights:", best_weights)
        print("Score:", best_score)

        return best_weights


    def evaluate_weights(self, df, ws, wd, wm):

        cri = ws * df["StaticRisk"] + wd * df["DynamicRisk"] + wm * df["ML_Risk"]

        score = cri.mean()

        return score