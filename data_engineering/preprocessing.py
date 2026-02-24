import pandas as pd
import numpy as np

df1 = pd.read_hdf("datasets/METR-LA.h5")
df1.replace(0, np.nan, inplace=True)
df1 = df1.interpolate(method="time")
df1 = df1.fillna(method="bfill").fillna(method="ffill")
df1.to_hdf("datasets/METR-LA_cleaned.h5", key="df1", mode="w")