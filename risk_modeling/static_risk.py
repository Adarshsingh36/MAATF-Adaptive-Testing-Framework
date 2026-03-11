import pandas as pd
from sklearn.preprocessing import MinMaxScaler

class StaticRiskModel:

    def __init__(self):
        self.scaler = MinMaxScaler()

    def compute(self, df):

        df = df.copy()

        static_features = []

        if "LOC" in df.columns:
            static_features.append("LOC")

        if "Complexity" in df.columns:
            static_features.append("Complexity")

        if "Coupling" in df.columns:
            static_features.append("Coupling")

        if len(static_features) == 0:
            df["StaticRisk"] = 0
            return df

        scaled = self.scaler.fit_transform(df[static_features])

        df["StaticRisk"] = scaled.mean(axis=1)

        return df