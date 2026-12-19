"""
DAT 260 Labs: statistical visualization

Matplotlib (procedural and object-oriented APIs) and Seaborn charts.
"""

import calendar
from math import cos, pi

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy.stats import norm


# --- Plotting an analytical graph: y = x^2 ---
x = np.linspace(-50, 50, 100)
y = np.power(x, 2)
plt.plot(x, y)
plt.savefig("uc_pyplot.jpg")
plt.show()


# --- Creating a graph with the object-oriented API ---
x = np.linspace(0, 10, 1000)
y = np.power(x, 2)
fig, ax = plt.subplots()
ax.plot(x, y)
plt.show()


# --- Plotting a heatmap of correlations ---
sns.set()
diamonds = pd.read_csv("data/diamonds.csv")
corr = diamonds.select_dtypes(include="number").corr()
sns.heatmap(corr, annot=True)
plt.show()


# --- Line graph and scatterplot with Seaborn ---
repair = pd.read_csv("data/Repair.csv")
sns.lineplot(x="Months_Last", y="Repair_time", data=repair,
             hue="Type_repair", palette=["red", "skyblue"])
plt.show()

sns.scatterplot(x="Months_Last", y="Repair_time", data=repair,
                hue="Type_repair", style="Type_repair")
plt.show()


# --- Using a box plot to spot outliers ---
ys = [cos(i * (pi / 4)) for i in range(50)]
ys[4] = ys[4] + 8.0
ys[20] = ys[20] + 5.0
plt.boxplot(ys)
plt.show()


# --- Creating a KDE plot: how noise affects the relationship ---
x = np.linspace(1, 10, 50)
n1 = np.random.normal(size=x.shape)
n2 = 0.5 * x * np.random.normal(size=x.shape)
comparison = pd.DataFrame({"x": x, "d1": 2 * x + 5 + n1, "d2": 2 * x + 5 + n2})
sns.kdeplot(comparison.d1)
sns.kdeplot(comparison.d2)
plt.show()


# --- Creating a bar chart of monthly sales ---
months = list(range(1, 13))
products_sold = [21766, 12490, 17601, 34240, 13022, 48310,
                 46399, 12131, 21109, 34046, 46393, 27469]
plt.bar(months, products_sold)
plt.xticks(months, [calendar.month_name[i] for i in months], rotation=60)
plt.xlabel("Months")
plt.ylabel("Products sold")
plt.show()


# --- Generating a normal distribution plot ---
sns.set(color_codes=True)
sns.set(rc={"figure.figsize": (10, 7)})
normal_data = norm.rvs(size=90000, loc=20, scale=30)
axis = sns.histplot(normal_data, bins=100, kde=True, color="skyblue")
axis.set(xlabel="Normal Distribution", ylabel="Frequency")
plt.show()
