import pandas as pd
from sklearn.preprocessing import MinMaxScaler

class DynamicRiskModel:

    def __init__(self):
        self.scaler = MinMaxScaler()

    def compute(self, df):

        df = df.copy()

        dynamic_features = []

        if "Coverage" in df.columns:
            df["CoverageGap"] = 1 - df["Coverage"]
            dynamic_features.append("CoverageGap")

        if "Churn" in df.columns:
            dynamic_features.append("Churn")

        if "PastDefects" in df.columns:
            dynamic_features.append("PastDefects")

        if len(dynamic_features) == 0:
            df["DynamicRisk"] = 0
            return df

        scaled = self.scaler.fit_transform(df[dynamic_features])

        df["DynamicRisk"] = scaled.mean(axis=1)

        return df