import os
import pandas as pd

def clean_excel_file(input_path=None, output_folder=None, output_name=None, punct_columns=None, df=None):
    """
    Cleans an Excel file with standard cleaning commands.
    Can either take a file path (`input_path`) or an in-memory DataFrame (`df`).
    
    punct_columns: list of column names where punctuation should be preserved
    """
    # --- 0. Read Excel if not passed as df ---
    if df is None:
        if input_path is None:
            raise ValueError("Either input_path or df must be provided.")
        df = pd.read_excel(input_path)

    # --- 1. Remove duplicates ---
    df = df.drop_duplicates()

    # --- 2. Drop completely empty rows and columns ---
    df = df.dropna(axis=0, how="all")  # empty rows
    df = df.dropna(axis=1, how="all")  # empty columns

    # --- 3. Handle missing numeric values ---
    df = df.fillna(df.median(numeric_only=True))

    # --- 4. Normalize column names ---
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

    # --- Normalize punctuation columns list if given ---
    if punct_columns:
        punct_columns = [c.strip().lower().replace(" ", "_") for c in punct_columns]

    # --- 5. Trim spaces in string columns ---
    for col in df.select_dtypes(include="object"):
        df[col] = df[col].str.strip()

    # --- 6. Remove unnecessary characters except for punctuation columns ---
    for col in df.select_dtypes(include="object"):
        if punct_columns and col in punct_columns:
            continue
        df[col] = df[col].str.replace(r"[^A-Za-z0-9\s]", "", regex=True)

    # --- 7. Convert numeric-looking strings to numeric ---
    for col in df.select_dtypes(include="object"):
        try:
            df[col] = pd.to_numeric(df[col])
        except:
            continue  # leave as string if conversion fails

    # --- 8. Save cleaned Excel ---
    if not output_name.endswith(".xlsx"):
        output_name += ".xlsx"
    output_file = os.path.join(output_folder, output_name)
    df.to_excel(output_file, index=False)

    return output_file
