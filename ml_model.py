# ml_model.py

import numpy as np
import copy

from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline


class DefectPredictor:
    def __init__(self, validation_mode="random-split", run_mode="simple"):

        self.validation_mode = validation_mode
        self.run_mode = run_mode

        # ✅ Proper model definitions
        self.models = {
            "RandomForest": RandomForestClassifier(n_estimators=200, random_state=42),
            "DecisionTree": DecisionTreeClassifier(random_state=42),

            # Scaled models
            "LogisticRegression": make_pipeline(
                StandardScaler(),
                LogisticRegression(max_iter=1000)
            ),
            "SVM": make_pipeline(
                StandardScaler(),
                SVC(probability=True)
            )
        }

        # Will store trained RandomForest for feature importance
        self.trained_rf_model = None

    # ==========================================
    # MAIN ENTRY
    # ==========================================
    def train_and_evaluate(self, data, feature_columns):

        if self.run_mode == "simple":
            return self._simple_mode(data, feature_columns)

        elif self.run_mode == "publication":
            return self._publication_mode(data, feature_columns)

        else:
            raise ValueError("Unknown run_mode")

    # ==========================================
    # SIMPLE MODE
    # ==========================================
    def _simple_mode(self, data, feature_columns):

        X = data[feature_columns]
        y = data["CurrentDefect"]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.3, stratify=y, random_state=42
        )

        model_outputs = {}

        for name, base_model in self.models.items():

            model = copy.deepcopy(base_model)
            model.fit(X_train, y_train)

            probs = model.predict_proba(X_test)[:, 1]
            preds = (probs > 0.5).astype(int)

            acc = accuracy_score(y_test, preds)
            auc = roc_auc_score(y_test, probs)

            print(f"\nModel: {name}")
            print(f"Accuracy: {acc:.4f}")
            print(f"AUC: {auc:.4f}")

            model_outputs[name] = {
                "model": model,
                "probs": probs,
                "accuracy": acc,
                "auc": auc
            }

            # Store trained RF for feature importance
            if name == "RandomForest":
                self.trained_rf_model = model

        return X_test, y_test, model_outputs

    # ==========================================
    # PUBLICATION MODE
    # ==========================================
    def _publication_mode(self, data, feature_columns):

        if self.validation_mode == "random-split":
            return self._simple_mode(data, feature_columns)

        elif self.validation_mode == "cross-project":
            return self._cross_project_validation(data, feature_columns)

        elif self.validation_mode == "time-aware":
            return self._time_aware_validation(data, feature_columns)

        else:
            raise ValueError("Unknown validation mode")

    # ==========================================
    # CROSS-PROJECT VALIDATION
    # ==========================================
    def _cross_project_validation(self, data, feature_columns):

        results = []
        projects = data["Project"].unique()

        for project in projects:

            train_data = data[data["Project"] != project]
            test_data = data[data["Project"] == project]

            X_train = train_data[feature_columns]
            y_train = train_data["CurrentDefect"]

            X_test = test_data[feature_columns]
            y_test = test_data["CurrentDefect"]

            fold_outputs = {}

            for name, base_model in self.models.items():

                model = copy.deepcopy(base_model)
                model.fit(X_train, y_train)

                probs = model.predict_proba(X_test)[:, 1]
                preds = (probs > 0.5).astype(int)

                acc = accuracy_score(y_test, preds)
                auc = roc_auc_score(y_test, probs)

                print(f"\n[Cross-Project] {name} | Held-out Project: {project}")
                print(f"Accuracy: {acc:.4f}")
                print(f"AUC: {auc:.4f}")

                fold_outputs[name] = {
                    "model": model,
                    "probs": probs,
                    "accuracy": acc,
                    "auc": auc
                }

                if name == "RandomForest":
                    self.trained_rf_model = model

            results.append((X_test, y_test, fold_outputs))

        return results

    # ==========================================
    # TIME-AWARE VALIDATION
    # ==========================================
    def _time_aware_validation(self, data, feature_columns):

        results = []
        releases = sorted(data["Release"].unique())

        for i in range(1, len(releases)):

            train_data = data[data["Release"] == releases[i - 1]]
            test_data = data[data["Release"] == releases[i]]

            X_train = train_data[feature_columns]
            y_train = train_data["CurrentDefect"]

            X_test = test_data[feature_columns]
            y_test = test_data["CurrentDefect"]

            fold_outputs = {}

            for name, base_model in self.models.items():

                model = copy.deepcopy(base_model)
                model.fit(X_train, y_train)

                probs = model.predict_proba(X_test)[:, 1]
                preds = (probs > 0.5).astype(int)

                acc = accuracy_score(y_test, preds)
                auc = roc_auc_score(y_test, probs)

                print(f"\n[Time-Aware] {name} | {releases[i-1]} → {releases[i]}")
                print(f"Accuracy: {acc:.4f}")
                print(f"AUC: {auc:.4f}")

                fold_outputs[name] = {
                    "model": model,
                    "probs": probs,
                    "accuracy": acc,
                    "auc": auc
                }

                if name == "RandomForest":
                    self.trained_rf_model = model

            results.append((X_test, y_test, fold_outputs))

        return results

    # ==========================================
    # FEATURE IMPORTANCE
    # ==========================================
    def print_feature_importance(self, feature_columns):

        if self.trained_rf_model is None:
            print("RandomForest not trained yet. Cannot compute feature importance.")
            return

        importances = self.trained_rf_model.feature_importances_

        print("\n===== FEATURE IMPORTANCE (RandomForest) =====")

        for feature, importance in sorted(
            zip(feature_columns, importances),
            key=lambda x: x[1],
            reverse=True
        ):
            print(f"{feature}: {importance:.4f}")

        print("===========================================\n")