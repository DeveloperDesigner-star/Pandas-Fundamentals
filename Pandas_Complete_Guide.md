# Pandas — Complete Study Guide

A complete, topic-by-topic guide to Pandas — the core library for working with structured (tabular) data in Python.

---

## 1. What is Pandas and Why Does It Matter?

**Pandas** is Python's main library for working with structured (tabular) data — think spreadsheets or SQL tables, but inside Python. It's built on top of NumPy, so under the hood, all your data is still stored as fast NumPy arrays.

```python
import pandas as pd
```

Pandas has two core data structures:
- **`Series`** — a single column of data (1-dimensional)
- **`DataFrame`** — a full table of data, made up of multiple Series (2-dimensional)

---

## 2. Series — One-Dimensional Data

```python
mobile = pd.Series(['Samsung', 'Nokia', 'Iphone', 'Huawei', 'Realme'])
print(mobile)
```

A `Series` is like a single labeled column — each value automatically gets an index (0, 1, 2, ...) unless you specify your own.

```python
mybag = pd.Series(['Pen', 'book', 'Register'])
mybag
```

---

## 3. DataFrame — Two-Dimensional Data

A `DataFrame` combines multiple `Series` into a table, where each `Series` becomes a column.

```python
dataframe = pd.DataFrame({'Electronics': mybag, 'items': mobile})
dataframe
```
> Note: when Series of different lengths are combined this way, pandas aligns them by index and fills any missing spots with `NaN` (Not a Number — pandas' way of representing missing data).

---

## 4. Importing and Exporting Data

The most common file format for tabular data is **CSV** (Comma-Separated Values).

```python
# Import data
heart_df = pd.read_csv("heart_disease_sample.csv")
heart_df
```

**Components of a DataFrame:**
- **Columns** → `axis=1`
- **Rows** → `axis=0`
- An extra unlabeled column on the far left — the **index** — is automatically added to every DataFrame. Rows and columns together make up the full data table.

**Exporting data:**
```python
heart_df.to_csv("modified_v1.csv", index=False)   # index=False -> don't save the index as a column
```

⚠️ If you forget `index=False`, the index gets saved as a real column. Then when you re-import the file, you'll see an extra unnamed column that wasn't part of your original data:
```python
heart_df = pd.read_csv("modified_v1.csv")   # would show an extra "Unnamed: 0" column if index wasn't excluded
```

---

## 5. Describing Data with Attributes

```python
heart_df.dtypes     # data type of every column (int64, float64, object, etc.)
heart_df.columns      # list of all column names
heart_df.index          # information about the row index (start, stop, step)
```

**Statistical summary:**
```python
heart_df.describe()   # count, mean, std, min, max, quartiles -- only for NUMERIC columns
heart_df.info()         # column names, non-null counts, and dtypes -- a quick health check of the data
heart_df.mean()          # mean of every numeric column (non-numeric columns are ignored)
```

`.mean()` also works directly on a `Series`:
```python
test = pd.Series([1, 2, 3, 4, 5, 6])
test.mean()   # 3.5
```

---

## 6. Accessing Columns

```python
heart_df['age']            # access a single column -> returns a Series
heart_df['age'].sum()        # sum of every value in that column
```

---

## 7. Selecting Rows: head() and tail()

```python
heart_df.head()        # first 5 rows (default)
heart_df.head(15)        # first 15 rows -- you choose how many
heart_df.tail()            # last 5 rows (default)
heart_df.tail(10)            # last 10 rows
```

---

## 8. Indexing with `.loc` vs `.iloc`

- **`.loc`** — selects by **label** (the actual index value)
- **`.iloc`** — selects by **integer position** (0, 1, 2, ... regardless of the label)

These behave differently when a Series/DataFrame has a **custom index**:
```python
mobile = pd.Series(
    ['Samsung', 'Nokia', 'Iphone', 'Huawei', 'Realme'],
    index=[0, 2, 3, 4, 6]     # a custom, non-sequential index
)

mobile.loc[4]     # looks for the LABEL 4 -> returns 'Huawei'
mobile.iloc[4]      # looks at POSITION 4 (the 5th item, counting from 0) -> returns 'Realme'
```

The same applies to DataFrames:
```python
heart_df.loc[3]           # row labeled 3 (by index)
heart_df.iloc[296]           # the 297th row by position, regardless of its label
heart_df.iloc[:5]              # the first 5 rows by position
heart_df.head(5)                 # produces the same result as iloc[:5] here, since the index is sequential
```

---

## 9. Accessing Columns — Bracket Notation vs. Dot Notation

```python
heart_df['trestbps']       # always works, regardless of the column name
heart_df.trestbps            # also works, BUT only if the column name has no spaces
                               # or special characters, and doesn't clash with a
                               # built-in DataFrame method/attribute name
```
**Best practice:** stick with bracket notation `df['column']` — it always works and avoids ambiguity.

---

## 10. Filtering Data (Boolean Indexing)

You can filter rows by putting a condition inside the square brackets:
```python
heart_df[heart_df['sex'] == 0]         # only rows where sex equals 0
heart_df[heart_df['oldpeak'] <= 4]       # only rows where oldpeak is 4 or less
```
This works because `heart_df['sex'] == 0` produces a `True`/`False` Series, and pandas keeps only the rows marked `True`.

---

## 11. Comparing Columns: `crosstab` and `groupby`

**`pd.crosstab()`** — compares exactly **two** columns, showing how often each combination of values occurs:
```python
pd.crosstab(heart_df["sex"], heart_df["exang"])
```

**`.groupby()`** — use this when comparing **more than two** columns, or when you want a summary statistic (like mean) per group:
```python
heart_df.groupby(['chol']).mean()   # average of every numeric column, grouped by cholesterol level
```

---

## 12. Plotting Data

Pandas has built-in, quick plotting powered by Matplotlib.

```python
heart_df['trestbps'].plot()    # line plot of the column's values in order
heart_df['slope'].plot()

heart_df['slope'].hist()        # histogram -- shows how the values are DISTRIBUTED/spread out
heart_df['thal'].hist()
```

---

## 13. Cleaning "Dirty" Numeric Columns (e.g. currency strings)

Sometimes a numeric-looking column is stored as **text** because it includes symbols like `$` or commas (e.g. `"$12,900.00"`). Pandas can't compute statistics or plot a histogram on that column until it's cleaned into real numbers.

```python
sample_prices = pd.Series(["$12,900.00", "$8,500.50", "$1,200.00"])

# Remove $, spaces, commas, and the decimal point, then convert to int
cleaned = sample_prices.str.replace(r'[\$,\s]', '', regex=True)   # strip $, commas, spaces
cleaned = cleaned.str.replace(r'\.\d+', '', regex=True)             # drop the decimal portion
cleaned = cleaned.astype(int)
print(cleaned)   # 12900, 8500, 1200
```
`.str` unlocks string methods (like `.replace()`) on every value in a column at once, and `.astype(int)` converts the cleaned text into real integers so it can be summarized, plotted, or used in calculations.

---

## 14. Changing Data — Text Formatting

```python
players_df = pd.read_csv("players_fifa23_sample.csv")

players_df['Name']                   # original column, e.g. "Ali Malik"
players_df['Name'].str.lower()         # convert every name to lowercase, e.g. "ali malik"
```

---

## 15. Handling Missing Values (`NaN`)

Real-world data almost always has gaps. Pandas represents a missing value as `NaN` (Not a Number).

```python
players_df['NationalNumber']              # may contain NaN for players without one
players_df['NationalNumber'].tail()

# Fill missing values with 0, then convert the whole column to a clean integer type
players_df['NationalNumber'] = (
    players_df['NationalNumber']
    .fillna(0)
    .astype(int)
)
```

**Why fill before converting to int?** A column with any `NaN` values is stored as `float64` (since `NaN` isn't a valid integer). You must fill the gaps first, *then* convert to `int`.

```python
players_df['NationalNumber'].mean()   # works even with NaN present -- NaN values are simply skipped
```

**Filling with the column's own mean** (a common way to handle missing numeric data without discarding rows):
```python
players_df['NationalNumber'].fillna(
    players_df['NationalNumber'].mean(),
    inplace=True     # inplace=True modifies the ORIGINAL DataFrame directly, no reassignment needed
)
```

**Dropping missing values entirely:**
```python
players_df['NationalPosition'].dropna()     # returns a copy with NaN rows removed from just this column
players_df.dropna(inplace=True)               # removes any ROW that has a NaN in ANY column, permanently
```

---

## 16. Adding, Removing, and Changing Columns

**Add a new column from a `Series`** (values are matched up by index/position):
```python
new_column = pd.Series([1, 2, 3, 4, 5, 6, 7, 8])
players_df['newcolumn'] = new_column
```
If the new Series is shorter than the DataFrame, the extra rows are automatically filled with `NaN`:
```python
players_df['newcolumn'] = players_df['newcolumn'].fillna(10)   # fill any resulting gaps
```

**Create a new column from existing columns (element-wise math):**
```python
players_df['product'] = players_df['GKRating'] * players_df['newcolumn']   # multiply two columns together
```

**Assign a single constant value to an entire new column:**
```python
players_df['productnew'] = 12       # every row gets the value 12
players_df['staff'] = True            # every row gets the boolean value True
print(players_df['staff'].dtype)         # bool
```

**Removing a column:**
```python
players_df.drop('CDMRating', axis=1, inplace=True)   # axis=1 means "drop a COLUMN" (not a row)
```

---

## 17. Manipulating Data — Shuffling and Resetting the Index

**Shuffle all rows randomly** with `.sample()`:
```python
players_df.sample(frac=1)   # frac=1 -> return 100% of rows, but in random order
                              # frac=0.5 -> return a random 50% of rows
```

**Reset the index back to a clean 0,1,2,... sequence** after shuffling, filtering, or dropping rows:
```python
players_df.reset_index(drop=True, inplace=True)   # drop=True discards the old, messy index
                                                       # instead of keeping it as a new column
```

---

## 18. Transforming Column Values

**Using `.apply()` with a `lambda` function** — apply a custom transformation to every value in a column:
```python
players_df['Height'] = players_df['Height'].apply(lambda x: x / 100)   # convert cm to meters
```

**Direct arithmetic on a whole column** (simpler, when no custom logic is needed):
```python
players_df['Weight'] = players_df['Weight'] / 1000   # convert grams to kilograms
```

---

## Summary — Why This All Matters for Machine Learning

- **Reading & exporting data** (`read_csv`/`to_csv`) is the very first step of any real project.
- **`.describe()`, `.info()`, `.dtypes`** are the fastest way to understand a new dataset before doing anything else.
- **Filtering and `groupby`** are used constantly to explore relationships in data (a core part of Exploratory Data Analysis, or "EDA").
- **Handling missing values** (`fillna`, `dropna`) is a mandatory cleaning step — most ML models cannot handle `NaN` values directly.
- **Adding/transforming columns** (`.apply()`, arithmetic) is exactly what "feature engineering" means in Machine Learning — creating new, more useful columns from existing data.

## What's Next

With Python, NumPy, and Pandas covered, the natural next steps are **Matplotlib/Seaborn** for deeper visualization, and then your first **Scikit-learn** model using a cleaned Pandas DataFrame as input.
