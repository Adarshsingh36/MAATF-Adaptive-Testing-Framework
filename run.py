import sys
import os
import pandas as pd

# Add project root to Python path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from dataset_adapter import normalize_dataset
from final_pipeline import run_pipeline


if __name__ == "__main__":

    # -----------------------------
    # Dataset path
    # -----------------------------

    dataset_path = "datasets\\nasa\\csv_result-JDT.csv"

    dataset_name = os.path.basename(dataset_path).replace(".csv", "")

    print("\nLoading dataset:", dataset_path)

    # -----------------------------
    # Load dataset
    # -----------------------------

    df = pd.read_csv(dataset_path)

    # -----------------------------
    # Normalize dataset
    # -----------------------------

    df = normalize_dataset(df)

    # -----------------------------
    # Save normalized dataset
    # -----------------------------

    temp_dataset = f"temp_{dataset_name}.csv"

    df.to_csv(temp_dataset, index=False)

    print("Dataset normalized:", temp_dataset)

    # -----------------------------
    # Run pipeline
    # -----------------------------

    run_pipeline(
        file_path=temp_dataset,
        run_mode="publication"
    )

    # -----------------------------
    # Rename output file
    # -----------------------------

    output_folder = "outputs"

    old_file = os.path.join(output_folder, "experiment_results.csv")

    new_file = os.path.join(output_folder, f"{dataset_name}_results.csv")

    if os.path.exists(old_file):
        os.rename(old_file, new_file)

        print("\nResults saved as:", new_file)