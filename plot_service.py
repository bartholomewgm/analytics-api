import pandas as pd
import matplotlib.pyplot as plt
import io
import base64


def generate_plot(uploaded_file, plot_type="hist"):
    df = pd.DataFrame(uploaded_file.data)
    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        raise ValueError("No numeric columns available")

    plt.figure()

    if plot_type == "hist":
        numeric_df.hist()
    elif plot_type == "box":
        numeric_df.plot(kind="box")
    elif plot_type == "line":
        numeric_df.plot()
    else:
        raise ValueError("Unsupported plot type")

    buffer = io.BytesIO()
    plt.savefig(buffer, format="png")
    buffer.seek(0)
    plt.close()

    return base64.b64encode(buffer.read()).decode("utf-8")
