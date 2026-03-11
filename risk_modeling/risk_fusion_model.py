import pandas as pd
from sklearn.linear_model import LogisticRegression


class RiskFusionModel:

    def __init__(self):

        self.model = LogisticRegression()

    def train(self, df, labels):

        X = df[["StaticRisk", "DynamicRisk", "ML_Risk"]]

        self.model.fit(X, labels)

    def compute_cri(self, df):

        X = df[["StaticRisk", "DynamicRisk", "ML_Risk"]]

        probs = self.model.predict_proba(X)[:, 1]

        df["CRI"] = probs

        return df