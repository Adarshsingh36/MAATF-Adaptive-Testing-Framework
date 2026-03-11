# data_loader.py

import pandas as pd


class DataLoader:
    def __init__(self, file_path):
        self.file_path = file_path
        self.data = None
        self.feature_columns = []

        # feature groups
        self.static_features = []
        self.dynamic_features = []

        self.validation_mode = None
        self.reliability_enabled = False

    def load(self):

        # ---------------------------------
        # LOAD DATA
        # ---------------------------------
        if self.file_path.endswith(".csv"):
            self.data = pd.read_csv(self.file_path)

        elif self.file_path.endswith(".xlsx"):
            self.data = pd.read_excel(self.file_path)

        else:
            raise ValueError("Unsupported file format. Use CSV or Excel.")

        print("Dataset loaded successfully.")
        print(f"Total rows (raw): {len(self.data)}")
        print(f"Columns found: {list(self.data.columns)}")

        # ---------------------------------
        # NASA DATASET COLUMN MAPPING
        # ---------------------------------

        column_map = {
            "loc": "LOC",
            "v(g)": "Complexity",
            "defects": "CurrentDefect"
        }

        for old, new in column_map.items():
            if old in self.data.columns:
                print(f"Renaming column '{old}' to '{new}' for compatibility.")
                self.data = self.data.rename(columns={old: new})

        # ---------------------------------
        # DATA CLEANING
        # ---------------------------------

        # handle label column name variations
        if "CurrentDefect" not in self.data.columns:

            candidates = [c for c in self.data.columns if "defect" in c.lower()]

            if candidates:
                chosen = candidates[0]
                print(f"Renaming column '{chosen}' to 'CurrentDefect' for compatibility.")
                self.data = self.data.rename(columns={chosen: "CurrentDefect"})
            else:
                raise KeyError(
                    "Mandatory label column 'CurrentDefect' not found and no defect-like alternative available."
                )

        # ---------------------------------
        # CREATE MODULE COLUMN IF MISSING
        # ---------------------------------

        if "Module" not in self.data.columns:
            print("Module column missing → generating synthetic module IDs.")
            self.data["Module"] = ["M_" + str(i) for i in range(len(self.data))]

        # ---------------------------------
        # REMOVE MISSING LABELS
        # ---------------------------------

        initial_rows = len(self.data)

        self.data = self.data.dropna(subset=["CurrentDefect"])

        removed_rows = initial_rows - len(self.data)

        if removed_rows > 0:
            print(f"Removed {removed_rows} rows with missing CurrentDefect labels.")

        # ensure label is numeric
        self.data["CurrentDefect"] = pd.to_numeric(
            self.data["CurrentDefect"], errors="coerce"
        )

        self.data = self.data.dropna(subset=["CurrentDefect"])

        # reset index after cleaning
        self.data = self.data.reset_index(drop=True)

        # ---------------------------------
        # PIPELINE DETECTION STEPS
        # ---------------------------------

        self._validate_schema()
        self._detect_features()
        self._group_features()
        self._detect_validation_mode()
        self._detect_reliability_capability()

        self._log_summary()

        return self.data

    # ---------------------------------
    # SCHEMA VALIDATION
    # ---------------------------------

    def _validate_schema(self):

        mandatory_columns = ["Module", "CurrentDefect"]

        for col in mandatory_columns:
            if col not in self.data.columns:
                raise ValueError(f"Mandatory column missing: {col}")

    # ---------------------------------
    # FEATURE DETECTION
    # ---------------------------------

    def _detect_features(self):

        excluded_columns = [
            "Module",
            "CurrentDefect",
            "Project",
            "Release",
            "Timestamp",
            "DetectionOrder"
        ]

        numeric_columns = self.data.select_dtypes(
            include=["int64", "float64"]
        ).columns.tolist()

        self.feature_columns = [
            col for col in numeric_columns if col not in excluded_columns
        ]

        if len(self.feature_columns) < 3:
            raise ValueError("At least 3 numeric feature columns required.")

    # ---------------------------------
    # FEATURE GROUPING
    # ---------------------------------

    def _group_features(self):

        for col in self.feature_columns:

            name = col.lower()

            if any(x in name for x in [
                "loc",
                "complexity",
                "cyclomatic",
                "fan",
                "coupling",
                "depth"
            ]):
                self.static_features.append(col)

            elif any(x in name for x in [
                "coverage",
                "churn",
                "defect",
                "bug",
                "change"
            ]):
                self.dynamic_features.append(col)

        if not self.static_features:
            self.static_features = self.feature_columns.copy()

    # ---------------------------------
    # VALIDATION MODE DETECTION
    # ---------------------------------

    def _detect_validation_mode(self):

        if "Release" in self.data.columns:
            self.validation_mode = "time-aware"

        elif "Project" in self.data.columns:
            self.validation_mode = "cross-project"

        else:
            self.validation_mode = "random-split"

    # ---------------------------------
    # RELIABILITY DETECTION
    # ---------------------------------

    def _detect_reliability_capability(self):

        if "Timestamp" in self.data.columns or "DetectionOrder" in self.data.columns:
            self.reliability_enabled = True
        else:
            self.reliability_enabled = False

    # ---------------------------------
    # SUMMARY LOG
    # ---------------------------------

    def _log_summary(self):

        print("\n===== DATASET SUMMARY =====")

        print(f"Validation Mode: {self.validation_mode}")
        print(f"Feature Columns Used: {self.feature_columns}")
        print(f"Static Features: {self.static_features}")
        print(f"Dynamic Features: {self.dynamic_features}")
        print(f"Reliability Module Enabled: {self.reliability_enabled}")

        print("===========================\n")