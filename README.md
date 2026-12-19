# DAT 260: Emerging Technologies and Big Data

Coursework from **DAT 260: Emerging Technologies and Big Data** at Southern New Hampshire University (Fall 2026), completed as part of my B.S. in Data Analytics.

This repository collects the Python code from my hands-on labs and the papers I wrote for the course. The labs cover data wrangling with pandas, statistical visualization, data preprocessing, and distributed data processing with Apache Spark.

## Skills demonstrated

| Area | Tools and techniques |
|---|---|
| Data wrangling | pandas DataFrames, filtering, `groupby`, `unstack`, adding, renaming, and dropping columns |
| Data cleaning | Missing-value detection, `dropna` with thresholds, forward and backward fill, type conversion with `to_numeric` |
| Outlier detection | Boolean filtering, interquartile range (IQR) method, box plots |
| Visualization | Matplotlib (procedural and object-oriented APIs), Seaborn heatmaps, line plots, scatterplots, KDE plots, histograms |
| Preprocessing | Separating numeric and categorical data, standardization with scikit-learn |
| Big data | PySpark DataFrames, reading CSV files into Spark, building DataFrames from `Row` schemas |
| Writing | Cloud computing evaluation, big data tools, IoT, AI, and cybersecurity |

## Repository structure

```
.
├── labs/
│   ├── 01_pandas_fundamentals.py      # Reading, grouping, filtering, and summarizing data
│   ├── 02_data_cleaning.py            # Missing values, outliers, normalization, reproducibility
│   ├── 03_visualization.py            # Matplotlib and Seaborn charts
│   └── 04_spark_dataframes.py         # PySpark DataFrame basics
├── writing/                           # Journals and Project Two paper
├── requirements.txt
└── README.md
```

## Running the labs

The labs were completed in the uCertify lab environment and in Jupyter notebooks. To run them locally:

```bash
pip install -r requirements.txt
```

Each script expects its datasets in a `data/` folder next to it. The datasets came from the course labs and are not included in this repository. Most are public, such as the iris, penguins, and diamonds datasets.

Running the Spark lab requires a local installation of Apache Spark with PySpark.

## What I learned

The most valuable habit I built in this course was checking a dataset's structure before writing any analysis. Several of my early errors came from assuming column names, such as grouping by `Gender` when the file actually used `sex`. Running `df.head()` and `df.columns` first now saves me time on every project.

Working in Spark showed me how the same DataFrame logic I use in pandas scales across partitions to data that is too large for one computer. My professional background is in insurance claims, fraud investigation, and operational reporting, and I see these tools as the next step beyond the spreadsheets and trackers I use at work.

## Author

**Fiera Hill**
B.S. Data Analytics candidate, Southern New Hampshire University (expected March 2027)
Claims Technician Analyst, commercial auto insurance
