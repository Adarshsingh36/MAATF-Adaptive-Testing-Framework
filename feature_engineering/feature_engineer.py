import pandas as pd
from sklearn.preprocessing import MinMaxScaler

class FeatureEngineer:

    def __init__(self):
        self.scaler = MinMaxScaler()

    # ---------------------------------
    # HANDLE MISSING VALUES
    # ---------------------------------
    def handle_missing(self, df):

        df = df.copy()

        numeric_cols = df.select_dtypes(include=["int64","float64"]).columns

        df[numeric_cols] = df[numeric_cols].fillna(0)

        return df


    # ---------------------------------
    # NORMALIZE FEATURES
    # ---------------------------------
    def normalize_features(self, df, feature_columns):

        df = df.copy()

        df[feature_columns] = self.scaler.fit_transform(df[feature_columns])

        return df


    # ---------------------------------
    # TEMPORAL ALIGNMENT
    # ---------------------------------
    def temporal_alignment(self, df):

        if "Release" not in df.columns:
            return df

        df = df.sort_values(by="Release")

        return df


    # ---------------------------------
    # FEATURE VALIDATION
    # ---------------------------------
    def validate_features(self, df, feature_columns):

        valid_features = []

        for feature in feature_columns:

            if df[feature].std() > 0:
                valid_features.append(feature)

        return valid_features


    # ---------------------------------
    # COMPLETE PIPELINE
    # ---------------------------------
    def process(self, df, feature_columns):

        df = self.handle_missing(df)

        feature_columns = self.validate_features(df, feature_columns)

        df = self.normalize_features(df, feature_columns)

        df = self.temporal_alignment(df)

        return df, feature_columns