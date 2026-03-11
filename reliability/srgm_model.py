import numpy as np
from scipy.optimize import curve_fit


class SRGM:

    def goel_okumoto(self, t, a, b):

        return a * (1 - np.exp(-b * t))


    def fit(self, defect_data):

        t = np.arange(1, len(defect_data) + 1)

        params, _ = curve_fit(self.goel_okumoto, t, defect_data)

        a, b = params

        predicted = self.goel_okumoto(t, a, b)

        residual = a - defect_data[-1]

        print("\n===== SRGM RESULTS =====")

        print("Estimated Total Defects:", round(a,2))
        print("Detection Rate:", round(b,4))
        print("Residual Defects:", round(residual,2))

        print("========================\n")

        return {
            "a": a,
            "b": b,
            "residual": residual,
            "predicted": predicted
        }
    