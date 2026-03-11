import pandas as pd

class DatasetBuilder:

    def build_dataset(self, loc_df, complexity_df, churn_df,
                      bug_df, coverage_df):

        df = loc_df.merge(complexity_df, on="Module", how="outer")

        df = df.merge(churn_df, on="Module", how="outer")

        df = df.merge(bug_df, on="Module", how="outer")

        df = df.merge(coverage_df, on="Module", how="outer")

        df = df.fillna(0)

        return df