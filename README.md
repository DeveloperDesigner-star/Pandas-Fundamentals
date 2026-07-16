# 🐼 Pandas Fundamentals

A complete, hands-on guide to Pandas — Series & DataFrames, reading/exporting CSVs, indexing, filtering, `groupby`/`crosstab`, plotting, missing-value handling, and column manipulation — with fully commented code and a study guide.

---

## 📂 Contents

| File | Description |
|---|---|
| [`pandas_fundamentals.py`](./pandas_fundamentals.py) | A single runnable Python script covering every topic below, with a comment explaining nearly every line. |
| [`Pandas_Complete_Guide.md`](./Pandas_Complete_Guide.md) | A structured, topic-by-topic study guide explained in plain language with examples. |
| [`Pandas_Complete_Guide.pdf`](./Pandas_Complete_Guide.pdf) | The same study guide as a PDF. |
| [`heart_disease_sample.csv`](./heart_disease_sample.csv) | Sample dataset used for import/export, filtering, `groupby`, and plotting examples. |
| [`players_fifa23_sample.csv`](./players_fifa23_sample.csv) | Sample dataset used for missing-value handling and column manipulation examples. |

---

## 📖 Topics Covered

- Series (1D) vs. DataFrame (2D)
- Building a DataFrame from multiple Series
- Importing (`read_csv`) and exporting (`to_csv`) data
- DataFrame components — rows (`axis=0`), columns (`axis=1`), and the index
- Describing data — `dtypes`, `columns`, `index`, `describe()`, `info()`, `mean()`
- Accessing columns and rows — `head()`, `tail()`, bracket vs. dot notation
- Indexing with `.loc` (by label) vs. `.iloc` (by position)
- Filtering data with boolean indexing
- Comparing columns — `pd.crosstab()` and `.groupby()`
- Plotting — `.plot()` and `.hist()`
- Cleaning "dirty" numeric columns (e.g. currency strings)
- Text formatting with `.str` methods
- Handling missing values — `fillna()`, `dropna()`, `inplace=True`
- Adding, removing, and transforming columns
- Shuffling data with `.sample()` and resetting the index
- Transforming values with `.apply()` and lambda functions

---

## 🚀 How to Use

Clone the repo:
```bash
git clone https://github.com/<your-username>/pandas-fundamentals.git
cd pandas-fundamentals
```

Install dependencies:
```bash
pip install pandas numpy matplotlib
```

Run the script:
```bash
python3 pandas_fundamentals.py
```

Or open `Pandas_Complete_Guide.md` / `Pandas_Complete_Guide.pdf` for a topic-by-topic read-through with explanations.

---

## 🗺️ What's Next

- **Matplotlib / Seaborn** — deeper data visualization
- **Scikit-learn** — classic Machine Learning (regression, classification, clustering)

---

## 🙋 About

A personal learning reference built while studying Pandas for Data Science, Machine Learning, and AI.
