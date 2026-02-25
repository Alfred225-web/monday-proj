import pandas as pd

def clean_dataframe(df):
    df = df.copy()

    # Normalize text
    df = df.applymap(lambda x: x.strip().title() if isinstance(x, str) else x)

    # Handle revenue columns
    for col in df.columns:
        if "revenue" in col.lower() or "amount" in col.lower():
            df[col] = (
                df[col]
                .str.replace(",", "", regex=False)
                .str.replace("₹", "", regex=False)
            )
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    # Convert date columns
    for col in df.columns:
        if "date" in col.lower():
            df[col] = pd.to_datetime(df[col], errors="coerce")

    return df