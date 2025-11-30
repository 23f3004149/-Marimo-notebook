# 23f3004149@ds.study.iitm.ac.in
# Complete single-file Marimo notebook demonstrating:
# - Variable dependencies
# - Interactive slider
# - Dynamic markdown
# - Self-documenting flow

import marimo

app = marimo.App()

@app.cell
def __():
    # Data source cell
    # Other cells depend on: df
    import pandas as pd
    import numpy as np

    np.random.seed(42)
    df = pd.DataFrame({
        "x": np.linspace(0, 100, 200),
        "noise": np.random.normal(0, 10, 200)
    })
    df["y"] = 0.5 * df["x"] + df["noise"]

    df
    return df

@app.cell
def __():
    # Slider widget cell
    # Downstream dependency: filtered_df, markdown cell
    import marimo as mo

    threshold = mo.ui.slider(0, 100, 1, 40, label="X Threshold")
    threshold
    return threshold

@app.cell
def __(df, threshold):
    # Data transformation cell
    # Depends on: df (cell 1), threshold (cell 2)
    filtered_df = df[df["x"] >= threshold.value]
    filtered_df
    return filtered_df

@app.cell
def __(filtered_df, threshold):
    # Dynamic markdown output reacting to slider value
    import marimo as mo

    mo.md(f"""
    ## 📊 Filtered Data Summary

    **Threshold:** `{threshold.value}`  
    **Rows Remaining:** `{len(filtered_df)}`  

    This section updates automatically as you move the slider.
    """)

# Run app
if __name__ == "__main__":
    app.run()
