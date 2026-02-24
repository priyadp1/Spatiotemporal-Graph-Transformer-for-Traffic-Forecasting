import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pickle 

df1 = pd.read_hdf("datasets/METR-LA.h5")
print("Reading HDF5 file.")
print("DF shape:")
print(df1.shape)
df1.index.freq = None # fix compatibility issue with older HDF5 files
print("DF head:")  
print(df1.head())
print("DF info:")
print(df1.info())
print("DF description:")
print(df1.describe())
print("Checking for missing values:")
print(df1.isnull().sum())

print("Reading pickle file.")
with open("datasets/adj_METR-LA.pkl", "rb") as f:
    adj_matrix = pickle.load(f, encoding="latin1")
print(list(adj_matrix))