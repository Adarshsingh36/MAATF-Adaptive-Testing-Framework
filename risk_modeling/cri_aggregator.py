class CRIAggregator:

    def __init__(self, w_static=0.3, w_dynamic=0.3, w_ml=0.4):

        self.w_static = w_static
        self.w_dynamic = w_dynamic
        self.w_ml = w_ml

    def compute(self, df, ml_probs):

        df = df.copy()

        df["ML_Risk"] = ml_probs

        df["CRI"] = (
            self.w_static * df["StaticRisk"]
            + self.w_dynamic * df["DynamicRisk"]
            + self.w_ml * df["ML_Risk"]
        )

        return df