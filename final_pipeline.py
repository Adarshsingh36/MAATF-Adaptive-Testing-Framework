from data_loader import DataLoader
from ml_model import DefectPredictor
from strategy_engine import StrategyEngine
from evaluation_engine import EvaluationEngine
from reliability_engine import ReliabilityEngine
from adaptive_engine import AdaptiveEngine
from real_execution_engine import RealExecutionEngine

# Layer 1
from data_acquisition.dataset_builder import DatasetBuilder
from data_acquisition.repo_miner import RepoMiner
from data_acquisition.commit_miner import CommitMiner
from data_acquisition.issue_miner import IssueMiner
from data_acquisition.test_miner import TestMiner

# Layer 2
from feature_engineering.feature_engineer import FeatureEngineer

# Layer 3
from risk_modeling.static_risk import StaticRiskModel
from risk_modeling.dynamic_risk import DynamicRiskModel
from risk_modeling.cri_aggregator import CRIAggregator
from risk_modeling.risk_threshold_controller import RiskThresholdController

# Layer 5
from strategy_orchestrator.strategy_manager import StrategyManager

import numpy as np
import pandas as pd
import os


def run_pipeline(file_path=None,
                 repo_path=None,
                 github_repo=None,
                 coverage_file=None,
                 run_mode="publication",
                 project_path=None,
                 cycles=3):

    print("\n==============================")
    print("  ML-Augmented Testing System ")
    print("==============================\n")

    results_log = []

    # ============================
    # DATA LOADING
    # ============================

    if repo_path is not None:

        repo_miner = RepoMiner(repo_path)
        static_df = repo_miner.extract_static_metrics()

        commit_miner = CommitMiner(repo_path)
        churn_df = commit_miner.extract_churn()

        issue_df = pd.DataFrame()
        if github_repo:
            issue_df = IssueMiner(github_repo).extract_bug_counts()

        coverage_df = pd.DataFrame()
        if coverage_file:
            coverage_df = TestMiner(coverage_file).extract_coverage()

        builder = DatasetBuilder()

        data = builder.merge_all(
            static_df,
            churn_df,
            issue_df,
            coverage_df
        )

        loader = DataLoader("temp.csv")
        loader.data = data
        loader._detect_features()

    else:

        loader = DataLoader(file_path)
        data = loader.load()

    # ============================
    # FEATURE ENGINEERING
    # ============================

    print("\n===== LAYER 2: FEATURE ENGINEERING =====")

    feature_engineer = FeatureEngineer()

    data, feature_columns = feature_engineer.process(
        data,
        loader.feature_columns
    )

    loader.feature_columns = feature_columns

    # ============================
    # RISK MODELS
    # ============================

    print("\n===== LAYER 3: RISK MODELING =====")

    static_model = StaticRiskModel()
    dynamic_model = DynamicRiskModel()
    cri_model = CRIAggregator()
    threshold_controller = RiskThresholdController()

    adaptive_engine = AdaptiveEngine()
    strategy_manager = StrategyManager()

    real_engine = None
    if project_path:
        real_engine = RealExecutionEngine()

    budgets = [0.1, 0.2, 0.3, 0.4]

    ml_scores = []

    # ============================
    # ADAPTIVE LOOP
    # ============================

    for cycle in range(cycles):

        print(f"\n=========== ADAPTIVE CYCLE {cycle+1} ===========")

        # Clean labels
        data["CurrentDefect"] = pd.to_numeric(data["CurrentDefect"], errors="coerce")
        data = data.dropna(subset=feature_columns + ["CurrentDefect"])
        data["CurrentDefect"] = data["CurrentDefect"].astype(int)
        data = data.reset_index(drop=True)

        model = DefectPredictor(
            validation_mode=loader.validation_mode,
            run_mode=run_mode
        )

        results = model.train_and_evaluate(data, feature_columns)

        # Handle validation types

        if loader.validation_mode == "random-split":

            X_test, y_test, model_outputs = results
            test_sets = [(X_test, y_test, model_outputs)]

        else:

            test_sets = results

        # ============================
        # STRATEGY LOOP
        # ============================

        for (X_test, y_test, model_outputs) in test_sets:

            X_test = X_test.copy()
            y_test = pd.Series(y_test).reset_index(drop=True)
            X_test = X_test.reset_index(drop=True)

            for model_name, output in model_outputs.items():

                probs = output["probs"]

                X_test["ML_Risk"] = probs

                X_test = static_model.compute(X_test)
                X_test = dynamic_model.compute(X_test)

                X_test = cri_model.compute(X_test, probs)
                X_test = threshold_controller.classify(X_test)

                for budget in budgets:

                    print(f"\n==== Budget {int(budget*100)}% | Model: {model_name} ====")

                    strategy_engine = StrategyEngine(top_percent=budget)

                    strategy_results = strategy_engine.evaluate_strategies(
                        X_test, y_test, probs
                    )

                    selected_strategy = strategy_manager.select_strategy(strategy_results)

                    ranked_df = strategy_manager.apply(
                        X_test,
                        selected_strategy
                    )

                    print("\n===== TEST EXECUTION =====")

                    n = int(len(ranked_df) * budget)

                    execution_df = ranked_df.head(n).copy()

                    labels = y_test.iloc[:n].values

                    execution_df["CurrentDefect"] = labels
                    execution_df["ActualDefect"] = labels

                    detected = execution_df["ActualDefect"].sum()

                    adaptive_engine.simulate_budget(
                        execution_df,
                        "CRI",
                        [budget]
                    )

                    if real_engine:
                        real_engine.run_tests_with_budget(project_path, 30)

                    print(f"Detected defects this cycle: {detected}")

                    # Keep schema consistent

                    for col in data.columns:
                        if col not in execution_df.columns:
                            execution_df[col] = np.nan

                    execution_df = execution_df[data.columns]

                    data = pd.concat([data, execution_df], ignore_index=True)

                    # Log results

                    results_log.append({
                        "Cycle": cycle + 1,
                        "Model": model_name,
                        "Budget": budget,
                        "Strategy": selected_strategy,
                        "DRE": strategy_results[selected_strategy]["DRE"],
                        "Cost": strategy_results[selected_strategy]["Cost"],
                        "CostEfficiency": strategy_results[selected_strategy]["CostEfficiency"],
                        "DetectedDefects": int(detected)
                    })

                    ml_scores.append(strategy_results[selected_strategy]["DRE"])

    # ============================
    # STATISTICAL ANALYSIS
    # ============================

    if len(ml_scores) > 1:

        evaluator = EvaluationEngine()

        evaluator.compare_strategies(
            np.array(ml_scores),
            None,
            None
        )

    # ============================
    # FEATURE IMPORTANCE
    # ============================

    model.print_feature_importance(feature_columns)

    # ============================
    # RELIABILITY MODEL
    # ============================

    if loader.reliability_enabled:

        print("\nRunning Reliability Modeling...\n")

        rel_engine = ReliabilityEngine()

        if "DetectionOrder" in data.columns:

            cumulative = data.sort_values("DetectionOrder")["CurrentDefect"].cumsum()
            rel_engine.fit_srgm(cumulative.values)

        elif "Timestamp" in data.columns:

            cumulative = data.sort_values("Timestamp")["CurrentDefect"].cumsum()
            rel_engine.fit_srgm(cumulative.values)

    # ============================
    # SAVE RESULTS
    # ============================

    print("\nTotal experiments logged:", len(results_log))

    if len(results_log) > 0:

        os.makedirs("outputs", exist_ok=True)

        results_df = pd.DataFrame(results_log)

        output_file = "outputs/experiment_results.csv"

        results_df.to_csv(output_file, index=False)

        print(f"\nResults saved to: {output_file}")

    print("\n===== PIPELINE COMPLETED SUCCESSFULLY =====\n")