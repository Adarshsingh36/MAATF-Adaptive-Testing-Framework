# reliability_engine.py

import numpy as np
from scipy.optimize import curve_fit

class ReliabilityEngine:

    # Goel-Okumoto Model
    def _srgm_model(self, t, a, b):
        return a * (1 - np.exp(-b * t))

    def fit_srgm(self, detection_order):

        """
        detection_order:
        List or array of cumulative defects over time
        """

        t = np.arange(1, len(detection_order) + 1)
        y = np.array(detection_order)

        try:
            params, _ = curve_fit(self._srgm_model, t, y, maxfev=10000)
            a, b = params

            predicted = self._srgm_model(t, a, b)
            residual_defects = a - y[-1]

            print("\n===== RELIABILITY MODEL RESULTS =====")
            print(f"Estimated Total Defects (a): {a:.2f}")
            print(f"Detection Rate (b): {b:.4f}")
            print(f"Residual Defects: {residual_defects:.2f}")
            print("======================================\n")

            return {
                "a": a,
                "b": b,
                "residual_defects": residual_defects,
                "predicted_curve": predicted
            }

        except Exception as e:
            print("SRGM fitting failed:", e)
            return None