import pandas as pd


def normalize_dataset(df):

    df = df.copy()

    # --------------------------------
    # Normalize column names
    # --------------------------------

    df.columns = [c.strip() for c in df.columns]

    column_map = {c.lower(): c for c in df.columns}

    # --------------------------------
    # Detect defect label column
    # --------------------------------

    defect_candidates = [
        "defects",
        "defect",
        "bug",
        "bugs",
        "is_buggy",
        "isdefective",
        "defective",
        "problem",
        "problems",
        "label",
        "currentdefect"
    ]

    label_col = None

    # Original exact matching logic
    for candidate in defect_candidates:
        if candidate in column_map:
            label_col = column_map[candidate]
            break

    # --------------------------------
    # Added fallback detection
    # (handles datasets like JDT)
    # --------------------------------

    if label_col is None:
        for col in df.columns:
            lower = col.lower()

            if "bug" in lower or "defect" in lower or "fault" in lower:
                label_col = col
                break

    if label_col is None:
        raise ValueError("Dataset must contain a defect label column.")

    df = df.rename(columns={label_col: "CurrentDefect"})

    # Refresh column map after rename
    column_map = {c.lower(): c for c in df.columns}

    # --------------------------------
    # Ensure module column exists
    # --------------------------------

    module_candidates = ["module", "file", "filename", "class", "classname"]

    module_col = None

    for candidate in module_candidates:
        if candidate in column_map:
            module_col = column_map[candidate]
            break

    if module_col is not None:
        df = df.rename(columns={module_col: "Module"})
    else:
        df["Module"] = [f"M{i}" for i in range(len(df))]

    # --------------------------------
    # Normalize common metric names
    # --------------------------------

    rename_metrics = {
        "loc": "LOC",
        "v(g)": "Complexity",
        "vg": "Complexity",
        "cyclomaticcomplexity": "Complexity",
    }

    for col in list(df.columns):

        lower = col.lower()

        if lower in rename_metrics:
            df = df.rename(columns={col: rename_metrics[lower]})

    # --------------------------------
    # Normalize defect label values
    # --------------------------------

    df["CurrentDefect"] = df["CurrentDefect"].astype(str).str.lower().str.strip()

    df["CurrentDefect"] = df["CurrentDefect"].replace({
        "y": 1,
        "yes": 1,
        "true": 1,
        "buggy": 1,
        "1": 1,
        "n": 0,
        "no": 0,
        "false": 0,
        "clean": 0,
        "0": 0
    })

    df["CurrentDefect"] = pd.to_numeric(df["CurrentDefect"], errors="coerce")

    df = df.dropna(subset=["CurrentDefect"])

    df["CurrentDefect"] = (df["CurrentDefect"] > 0).astype(int)

    # --------------------------------
    # Remove rows with all NaN features
    # --------------------------------

    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()

    if "CurrentDefect" in numeric_cols:
        numeric_cols.remove("CurrentDefect")

    df = df.dropna(subset=numeric_cols, how="all")

    # --------------------------------
    # Reset index
    # --------------------------------

    df = df.reset_index(drop=True)

    return df