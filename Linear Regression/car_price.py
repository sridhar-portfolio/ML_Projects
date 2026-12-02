from pathlib import Path
import pandas as pd

# Path to the directory containing this .ipynb file
filepath = Path().resolve()

# Dataset path
datapath = filepath.parent/"Datasets"/"car_features.csv"

# Create a pandas df
df=pd.read_csv(datapath)

# Cleaning column names
df.columns=df.columns.str.lower().str.replace(' ', '_')

# Converting all text values to lowercase
strings = list(df.dtypes[df.dtypes == "str"].index)
for col in strings:
    df[col] = df[col].str.lower().str.replace(' ', '_')


