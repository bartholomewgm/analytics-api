import pandas as pd
from app.models import db, AnalysisResult


def calculate_statistics(uploaded_file):
    df = pd.DataFrame(uploaded_file.data)
    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        raise ValueError("No numeric columns found")

    result = AnalysisResult(
        file_id=uploaded_file.id,
        mean=numeric_df.mean().to_dict(),
        median=numeric_df.median().to_dict(),
        correlation=numeric_df.corr().to_dict()
    )

    db.session.add(result)
    db.session.commit()

    return result


def clean_data(uploaded_file):
    df = pd.DataFrame(uploaded_file.data)

    df = df.drop_duplicates()
    df = df.fillna(df.mean(numeric_only=True))

    uploaded_file.data = df.to_dict()
    db.session.commit()

    return df
