class RiskThresholdController:

    def __init__(self, high_threshold=0.7, medium_threshold=0.4):

        self.high_threshold = high_threshold
        self.medium_threshold = medium_threshold


    def classify(self, df):

        df = df.copy()

        risk_levels = []

        for value in df["CRI"]:

            if value >= self.high_threshold:
                risk_levels.append("High")

            elif value >= self.medium_threshold:
                risk_levels.append("Medium")

            else:
                risk_levels.append("Low")

        df["RiskLevel"] = risk_levels

        return df


    def summary(self, df):

        print("\n===== RISK DISTRIBUTION =====")

        counts = df["RiskLevel"].value_counts()

        for level, count in counts.items():

            print(f"{level} Risk Modules: {count}")

        print("=============================\n")