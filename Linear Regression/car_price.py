from pathlib import Path
import pandas as pd

# Path to the directory containing this .ipynb file
filepath = Path().resolve()

# Dataset path
datapath = filepath.parent/"Datasets"/"car_features.csv"

# Create a pandas df
df=pd.read_csv(datapath)


