# MAATF-Adaptive-Testing-Framework
# MAATF: ML-Augmented Adaptive Testing Framework
### A Framework for Defect Prediction and Cost-Aware Software Testing

This repository implements **MAATF (ML-Augmented Adaptive Testing Framework)**, a research-oriented system designed to improve **software defect detection efficiency** using machine learning–based defect prediction combined with adaptive testing strategies under constrained testing budgets.

The framework integrates **defect prediction, risk modeling, strategy optimization, and adaptive feedback loops** to simulate real-world testing environments where resources are limited.

---

# Abstract

Software testing consumes a significant portion of software development resources, yet testing budgets are often constrained. Testing all modules uniformly is inefficient because defects tend to concentrate in a small subset of modules.

This project proposes an **ML-Augmented Adaptive Testing Framework (MAATF)** that prioritizes testing efforts based on predicted defect risk and dynamically evaluates testing strategies under varying resource constraints.

The framework:

- predicts defect-prone modules using machine learning models  
- ranks modules based on risk scores  
- simulates testing under multiple budget constraints  
- evaluates multiple test selection strategies  
- adapts future testing cycles using feedback from detected defects  

The framework supports heterogeneous defect datasets and provides experiment logs suitable for empirical research and statistical evaluation.

---

# Research Objectives

The system investigates the following research questions:

**RQ1:** Can machine learning improve defect detection efficiency compared to random testing?

**RQ2:** How do testing strategies perform under constrained testing budgets?

**RQ3:** Can adaptive feedback improve testing effectiveness across cycles?

**RQ4:** How does risk-based prioritization affect defect removal efficiency?

---

# System Architecture

The framework follows a **multi-layer experimental pipeline**.

```
Dataset
   ↓
Dataset Adapter
   ↓
Data Loader
   ↓
Feature Engineering
   ↓
ML Defect Prediction
   ↓
Risk Modeling
   ↓
Testing Strategy Evaluation
   ↓
Budget-Based Test Execution
   ↓
Adaptive Learning Loop
   ↓
Experiment Logging
```

Each layer is modular and designed for extensibility.

---

# Core Components

## 1. Dataset Adapter

The dataset adapter normalizes heterogeneous defect datasets by:

- identifying defect label columns
- converting labels to binary defect indicators
- standardizing metric names
- generating module identifiers when missing

This allows the framework to operate across datasets with different schemas.

---

## 2. Feature Engineering

The feature engineering layer prepares the dataset for model training by:

- extracting numeric software metrics
- separating static and dynamic features
- preparing feature vectors for machine learning models

---

## 3. Machine Learning Models

The framework evaluates multiple classification models:

- Random Forest
- Decision Tree
- Logistic Regression
- Support Vector Machine (SVM)

Each model produces:

- prediction probabilities
- classification metrics
- feature importance estimates

---

## 4. Risk Modeling

Predicted probabilities are transformed into risk scores used for prioritizing modules.

Risk aggregation integrates:

- static code metrics
- dynamic metrics (when available)
- ML defect probability

This produces a **Composite Risk Index (CRI)** used for module ranking.

---

## 5. Testing Strategy Evaluation

The framework compares different testing strategies.

### Risk-Based Strategy
Modules are tested in descending order of predicted defect risk.

### Random Strategy
Modules are selected randomly for testing.

### Coverage-Based Strategy
When coverage data exists, modules with lower test coverage are prioritized.

---

## 6. Budget-Constrained Testing Simulation

Testing is simulated using constrained budgets such as:

```
10%
20%
30%
40%
```

Only a subset of modules are tested, replicating real-world testing environments.

---

## 7. Adaptive Learning Loop

Testing outcomes are fed back into the system to simulate iterative testing cycles.

```
Cycle 1 → Detect defects
Cycle 2 → Updated training data
Cycle 3 → Improved predictions
```

This models continuous improvement in testing processes.

---

# Evaluation Metrics

The framework evaluates testing performance using several metrics.

### Defect Removal Efficiency (DRE)

```
DRE = Detected Defects / Total Defects
```

### Cost Efficiency

```
Cost Efficiency = DRE / Testing Cost
```

### Model Performance

- Accuracy
- AUC (Area Under ROC Curve)

---

# Supported Datasets

The framework supports common **software defect prediction datasets**.

| Dataset | Source |
|-------|------|
| CM1 | NASA PROMISE |
| JM1 | NASA PROMISE |
| KC1 | NASA PROMISE |
| KC2 | NASA PROMISE |
| PC1 | NASA PROMISE |
| JDT | Eclipse |

The dataset adapter enables **schema normalization**, allowing heterogeneous datasets to be processed automatically.

---

# Repository Structure

```
model/
│
├── dataset_adapter.py
├── data_loader.py
├── final_pipeline.py
├── run.py
│
├── ml_model.py
├── strategy_engine.py
├── adaptive_engine.py
├── evaluation_engine.py
├── reliability_engine.py
│
├── feature_engineering/
│   └── feature_engineer.py
│
├── risk_modeling/
│   ├── static_risk.py
│   ├── dynamic_risk.py
│   ├── cri_aggregator.py
│   └── risk_threshold_controller.py
│
├── strategy_orchestrator/
│   └── strategy_manager.py
│
├── datasets/
│   └── nasa/
│
└── outputs/
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/MAATF.git
cd MAATF
```

Install dependencies:

```bash
pip install pandas numpy scikit-learn
```

---

# Running Experiments

Run the framework with:

```bash
python run.py
```

Example configuration:

```python
run_pipeline(
    file_path="datasets/nasa/kc1.csv",
    run_mode="publication"
)
```

---

# Experiment Outputs

All experimental results are exported to:

```
outputs/experiment_results.csv
```

Example:

```
Cycle,Model,Budget,Strategy,DRE,Cost,CostEfficiency
1,RandomForest,0.1,risk_based,0.31,50,0.50
1,RandomForest,0.2,risk_based,0.52,100,0.41
```

These results can be used for:

- statistical analysis
- performance comparison
- visualization

---

# Research Applications

This framework supports experimentation in:

- defect prediction
- adaptive software testing
- cost-aware testing strategies
- empirical software engineering

---

# Author

**Adarsh Singh**  
B.Tech Computer Engineering  
NMIMS Mumbai  
**Swapnil Mukherjee**  
B.Tech Computer Engineering  
NMIMS Mumbai

Research Interests:

- Software Testing Optimization  
- Machine Learning for Software Engineering  
- Defect Prediction  
- Adaptive Testing Frameworks
