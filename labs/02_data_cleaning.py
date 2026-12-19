"""
DAT 260 Labs: data cleaning and preprocessing

Counting and handling missing values, detecting outliers with the IQR method,
simulating missing data reproducibly, and normalizing numeric columns.
"""

import collections
import random

import numpy as np
import pandas as pd
from sklearn import preprocessing


# --- Counting missing values ---
components = pd.DataFrame(
    [[np.nan, 45], ["Sulphur", 5], ["Oxygen", 8],
     [np.nan, 35], ["Carbon dioxide", 7]],
    columns=["Component", "Percentage"],
)
print(components["Component"].isnull().sum())  # 2 unnamed components


# --- Handling NaN values: drop columns with too many gaps ---
data = pd.DataFrame(
    [[np.nan, 24, np.nan, 10], [33, 49, 72, 67],
     [5, np.nan, np.nan, 6], [34, 43, 67, 52]],
    columns=list("PQRS"),
)
# Keep a column only if it has at least 3 real values (drops column R)
print(data.dropna(axis=1, thresh=3))


# --- Forward and backward filling ---
fruits = pd.DataFrame(
    [["Kiwi", np.nan], ["Grapes", 24], ["Watermelon", 30],
     ["Mango", np.nan], ["Orange", 25], ["Apple", np.nan]],
    columns=["Fruits", "Price"],
)
print(fruits.ffill())  # copy the value from the row above
print(fruits.bfill())  # copy the value from the row below


# --- Detecting outliers with the interquartile range ---
weight = pd.read_csv("data/weight.csv")
num = weight.select_dtypes(include="number")
q1 = num.quantile(0.25)
q3 = num.quantile(0.75)
iqr = q3 - q1
print(num < (q1 - 1.5 * iqr))  # True marks low outliers
print(num > (q3 + 1.5 * iqr))  # True marks high outliers


# --- High reproducibility: replace 10% of cells with NaN ---
df = pd.read_csv("data/bank.csv", sep=";")
random.seed(42)  # fixed seed so the same cells are replaced every run
replaced = collections.defaultdict(set)
ix = [(row, col) for row in range(df.shape[0]) for col in range(df.shape[1])]
random.shuffle(ix)
to_replace = int(round(0.1 * len(ix)))
for row, col in ix:
    # Leave at least one real value in every row
    if len(replaced[row]) < df.shape[1] - 1:
        df.iloc[row, col] = np.nan
        to_replace -= 1
        replaced[row].add(col)
        if to_replace == 0:
            break
print(df.isna().sum())


# --- Normalizing data: standardize numeric columns ---
bank = pd.read_csv("data/bank.csv", sep=";")
numeric = bank.select_dtypes(include=[np.number]).columns
categorical = bank.select_dtypes(exclude=[np.number]).columns
scaler = preprocessing.StandardScaler()
bank[numeric] = scaler.fit_transform(bank[numeric])
print(bank.head())
