
import pandas as pd
import re

def clean_text_data(df):
    df = df.copy()

    for column in df.select_dtypes(include=["object"]).columns:
        df[column] = df[column].apply(
            lambda value: value.strip()
            if isinstance(value, str)
            else value
        )

    return df


def validate_emails(df):
    invalid_emails = 0

    email_columns = [
        col for col in df.columns
        if col.lower().strip() == "email"
    ]

    if email_columns:
        email_col = email_columns[0]
        pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

        for value in df[email_col]:
            if pd.notna(value) and str(value).strip():
                if not re.match(pattern, str(value).strip()):
                    invalid_emails += 1

    return invalid_emails


def clean_data(df):
    df = df.copy()

    original_rows = len(df)
    df.columns = df.columns.astype(str).str.strip()

    missing_values = int(df.isna().sum().sum())

    df = clean_text_data(df)

    duplicate_rows = int(df.duplicated().sum())
    df = df.drop_duplicates().copy()

    invalid_emails = validate_emails(df)

    statistics = {
        "Original Rows": original_rows,
        "Final Rows": len(df),
        "Duplicates Removed": duplicate_rows,
        "Missing Values Found": missing_values,
        "Invalid Emails Found": invalid_emails
    }

    return df, statistics
