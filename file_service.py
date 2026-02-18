import pandas as pd
from app.models import db, UploadedFile


def process_file(file):
    extension = file.filename.rsplit(".", 1)[1].lower()

    if extension == "csv":
        df = pd.read_csv(file)
    elif extension == "xlsx":
        df = pd.read_excel(file)
    else:
        raise ValueError("Unsupported file format")

    return df, extension


def save_file(filename, file_type, df):
    uploaded_file = UploadedFile(
        filename=filename,
        file_type=file_type,
        data=df.to_dict()
    )

    db.session.add(uploaded_file)
    db.session.commit()

    return uploaded_file
