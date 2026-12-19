"""
DAT 260 Labs: pandas fundamentals

Reading CSV files, summarizing numeric columns, grouping, filtering,
and modifying DataFrame columns.
"""

import numpy as np
import pandas as pd


# --- Reading data from a CSV file ---
diamonds = pd.read_csv("data/diamonds.csv")
print(diamonds)


# --- Grouping a DataFrame: mean weight for each sex code (0, 1, 2) ---
weight = pd.read_csv("data/weight.csv")
print(weight.head())  # check column names first: weight, sex
print(weight.groupby("sex")["weight"].mean())


# --- Detecting outliers: athletes recorded with a weight of zero ---
print(weight[weight["weight"] == 0])


# --- Viewing the standard deviation of numeric columns ---
penguins = pd.read_csv("data/penguins.csv")
numeric_cols = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]
print(penguins[numeric_cols].std())


# --- Displaying histograms of numeric columns ---
penguins[numeric_cols].hist()


# --- Calculating the mean value per district on a single date ---
housing = pd.read_csv(
    "data/Boston_housing_data_clean.csv", dtype={"locationid": np.int64}
)
on_date = housing[pd.to_datetime(housing["date"]) == "2016-03-27"]
print(on_date.groupby("locationdistrict")["medv"].mean().round(1))


# --- Applying a function to a column: convert radionuclide readings to numbers ---
radnet = pd.read_csv("data/RadNet_Laboratory_Analysis.csv")
radionuclides = ["Cs-134", "Cs-136", "Cs-137", "I-131", "I-132",
                 "I-133", "Te-129", "Te-129m", "Te-132"]
# Readings like "Non-detect" become NaN instead of raising an error
radnet[radionuclides] = radnet[radionuclides].apply(pd.to_numeric, errors="coerce")
print(radnet[radionuclides].dtypes)


# --- Filtering data: keep only numeric columns ---
repair = pd.read_csv("data/Repair.csv")
print(repair.select_dtypes(include="number"))


# --- Removing and adding columns ---
iris = pd.read_csv("data/iris.csv")
iris = iris.drop("Sepal.Length", axis=1)
iris["Half_sepal_width"] = 2.0
print(iris.head())


# --- Pivoting with groupby and unstack: yes/no responses by month ---
bank = pd.read_csv("data/bank.csv", sep=";")  # this file uses semicolons
bank.groupby(["month", "y"]).size().unstack().plot(
    kind="bar", stacked=True, figsize=(20, 10)
)
