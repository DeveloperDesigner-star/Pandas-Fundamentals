"""
Pandas Fundamentals — Complete Reference Script
=================================================
A single, runnable file covering core Pandas concepts, with a comment
explaining nearly every line.

Author: Ahmad
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')          # non-interactive backend so plots save to file instead of popping up
import matplotlib.pyplot as plt


# =========================================================================
# 1. WHAT IS PANDAS
# =========================================================================
# Pandas is Python's library for working with structured/tabular data.
# It's built on top of NumPy -- all the data is stored as fast NumPy arrays
# under the hood. Two core structures:
#   Series    -> a single column of data (1D)
#   DataFrame -> a full table made of multiple Series (2D)


# =========================================================================
# 2. SERIES -- ONE-DIMENSIONAL DATA
# =========================================================================

mobile = pd.Series(['Samsung', 'Nokia', 'Iphone', 'Huawei', 'Realme'])
print(mobile)

mybag = pd.Series(['Pen', 'book', 'Register'])
print(mybag)


# =========================================================================
# 3. DATAFRAME -- TWO-DIMENSIONAL DATA
# =========================================================================

# Combining two Series into a DataFrame -- each Series becomes a column.
# NOTE: mybag has 3 items and mobile has 5 -- pandas aligns by index and
# fills any missing spots with NaN (Not a Number = pandas' missing-value marker).
dataframe = pd.DataFrame({'Electronics': mybag, 'items': mobile})
print(dataframe)


# =========================================================================
# 4. IMPORTING AND EXPORTING DATA (CSV)
# =========================================================================

# --- Build a sample "Heart Disease" style dataset ---
np.random.seed(42)
n = 300
heart_df = pd.DataFrame({
    'age': np.random.randint(29, 78, n),
    'sex': np.random.randint(0, 2, n),
    'cp': np.random.randint(0, 4, n),
    'trestbps': np.random.randint(94, 201, n),
    'chol': np.random.randint(126, 565, n),
    'fbs': np.random.randint(0, 2, n),
    'restecg': np.random.randint(0, 3, n),
    'thalach': np.random.randint(71, 203, n),
    'exang': np.random.randint(0, 2, n),
    'oldpeak': np.round(np.random.uniform(0, 6.2, n), 1),
    'slope': np.random.randint(0, 3, n),
    'ca': np.random.randint(0, 4, n),
    'thal': np.random.randint(0, 4, n),
    'target': np.random.randint(0, 2, n),
})
heart_df.to_csv('heart_disease_sample.csv', index=False)   # save it so read_csv below has something to load

# Import data -- the most common tabular file format is CSV
heart_df = pd.read_csv("heart_disease_sample.csv")
print(heart_df)

# Components of a DataFrame:
# - Columns  -> axis=1
# - Rows     -> axis=0
# - An extra unlabeled "index" column is automatically added to every DataFrame
# - Rows + columns together make up the full data table

# Export data
heart_df.to_csv("modified_v1.csv", index=False)   # index=False -> don't save the index as its own column

# Re-import -- if index=False wasn't used when saving, re-importing would
# show an extra "Unnamed: 0" column that wasn't part of the original data
heart_df = pd.read_csv("modified_v1.csv")
print(heart_df)


# =========================================================================
# 5. DESCRIBING DATA WITH ATTRIBUTES
# =========================================================================

print(heart_df.dtypes)     # data type of every column
print(heart_df.columns)      # list of all column names
new = heart_df.columns
print(new)
print(heart_df.index)          # info about the row index (start, stop, step)

print(heart_df.describe())    # statistical summary -- numeric columns only
print(heart_df.info())          # column names, non-null counts, dtypes -- a quick data health check
print(heart_df.mean(numeric_only=True))   # mean of every numeric column

# .mean() also works directly on a Series
test = pd.Series([1, 2, 3, 4, 5, 6])
print(test.mean())   # 3.5


# =========================================================================
# 6. ACCESSING COLUMNS
# =========================================================================

print(heart_df)
print(heart_df['age'])           # a single column -> returns a Series
print(heart_df['age'].sum())       # sum of every value in that column


# =========================================================================
# 7. SELECTING ROWS: head() AND tail()
# =========================================================================

print(heart_df.head())         # first 5 rows (default)
print(heart_df.head(15))         # first 15 rows
print(heart_df.tail())             # last 5 rows (default)
print(heart_df.tail(10))             # last 10 rows


# =========================================================================
# 8. INDEXING WITH .loc vs .iloc
# =========================================================================
# .loc  -> select by LABEL (the actual index value)
# .iloc -> select by INTEGER POSITION (0, 1, 2, ... regardless of the label)

mobile = pd.Series(
    ['Samsung', 'Nokia', 'Iphone', 'Huawei', 'Realme'],
    index=[0, 2, 3, 4, 6]     # a custom, non-sequential index
)
print(mobile)

print(mobile.loc[4])    # looks for the LABEL 4    -> 'Huawei'
print(mobile.iloc[4])     # looks at POSITION 4      -> 'Realme' (the 5th item)

print(heart_df)
print(heart_df.loc[3])            # row labeled 3
print(heart_df.iloc[296])            # the 297th row by position
print(heart_df.iloc[:5])               # first 5 rows by position
print(heart_df.head(5))                  # same result as iloc[:5] here (sequential index)


# =========================================================================
# 9. BRACKET NOTATION vs. DOT NOTATION FOR COLUMNS
# =========================================================================

print(heart_df['trestbps'])       # always works, regardless of column name
print(heart_df.trestbps)            # also works here -- BUT breaks if the column name has
                                       # spaces/special characters, so bracket notation is safer


# =========================================================================
# 10. FILTERING DATA (BOOLEAN INDEXING)
# =========================================================================

print(heart_df[heart_df['sex'] == 0])           # only rows where sex equals 0
print(heart_df[heart_df['oldpeak'] <= 4])         # only rows where oldpeak is 4 or less


# =========================================================================
# 11. COMPARING COLUMNS: crosstab AND groupby
# =========================================================================

# crosstab -- compares exactly two columns, counting how often each
# combination of values occurs together
print(pd.crosstab(heart_df["sex"], heart_df["exang"]))

# groupby -- use when comparing MORE than two columns, or summarizing
# (e.g. average) per group
print(heart_df.groupby(['chol']).mean(numeric_only=True))

print(heart_df.dtypes)


# =========================================================================
# 12. PLOTTING DATA
# =========================================================================

plt.figure()
heart_df['trestbps'].plot()             # line plot of the column's values in order
plt.savefig('trestbps_plot.png')
plt.close()

plt.figure()
heart_df['slope'].plot()
plt.savefig('slope_plot.png')
plt.close()

plt.figure()
heart_df['slope'].hist()                  # histogram -- shows how values are distributed/spread out
plt.savefig('slope_hist.png')
plt.close()

plt.figure()
heart_df['thal'].hist()
plt.savefig('thal_hist.png')
plt.close()


# =========================================================================
# 13. CLEANING "DIRTY" NUMERIC COLUMNS (e.g. currency strings)
# =========================================================================
# A numeric-looking column stored as TEXT (e.g. "$12,900.00") can't be used
# for math/plots until it's cleaned into real numbers.

sample_prices = pd.Series(["$12,900.00", "$8,500.50", "$1,200.00"])

cleaned = sample_prices.str.replace(r'[\$,\s]', '', regex=True)   # strip $, commas, spaces
cleaned = cleaned.str.replace(r'\.\d+', '', regex=True)             # drop the decimal portion
cleaned = cleaned.astype(int)                                         # convert the cleaned text to int
print(cleaned)   # 12900, 8500, 1200


# =========================================================================
# 14. CHANGING DATA -- TEXT FORMATTING
# =========================================================================

# --- Build a sample "FIFA23 players" style dataset ---
m = 60
first_names = ['Ahmad', 'Ali', 'Zain', 'Bilal', 'Hamza', 'Usman', 'Omar', 'Faisal', 'Tariq', 'Saad']
last_names = ['Khan', 'Malik', 'Butt', 'Sheikh', 'Raza', 'Iqbal', 'Chaudhry', 'Aslam', 'Farooq', 'Nawaz']
names = [f"{np.random.choice(first_names)} {np.random.choice(last_names)}" for _ in range(m)]

national_number = np.random.choice(list(range(1, 100)) + [np.nan] * 15, size=m)
national_position = np.random.choice(
    ['GK', 'CB', 'LB', 'RB', 'CM', 'CDM', 'CAM', 'LW', 'RW', 'ST', np.nan, np.nan], size=m
)

players_df = pd.DataFrame({
    'Name': names,
    'NationalNumber': national_number,
    'NationalPosition': national_position,
    'GKRating': np.random.randint(5, 90, m),
    'Height': np.random.randint(160, 200, m),        # cm
    'Weight': np.random.randint(60000, 95000, m),      # grams
    'CDMRating': np.random.randint(30, 90, m),
})
players_df.to_csv('players_fifa23_sample.csv', index=False)
players_df = pd.read_csv("players_fifa23_sample.csv")
print(players_df)

print(players_df['Name'])                 # original column, e.g. "Ali Malik"
print(players_df['Name'].str.lower())       # every name converted to lowercase


# =========================================================================
# 15. HANDLING MISSING VALUES (NaN)
# =========================================================================

print(players_df.head(15))
print(players_df['NationalNumber'])
print(players_df['NationalNumber'].tail())

# Fill missing values with 0, then convert the whole column to a clean int type.
# (A column with any NaN is stored as float64 -- you must fill gaps BEFORE
#  converting to int, since NaN isn't a valid integer.)
players_df['NationalNumber'] = (
    players_df['NationalNumber']
    .fillna(0)
    .astype(int)
)
print(players_df['NationalNumber'])
print(players_df['NationalNumber'].mean())   # works fine, no NaN left to worry about here

# Filling with the column's own mean (common way to handle missing numeric
# data without discarding rows) -- inplace=True modifies the DataFrame directly
players_df['NationalNumber'].fillna(players_df['NationalNumber'].mean(), inplace=True)

print(players_df['NationalPosition'])
print(players_df['NationalPosition'].dropna())    # returns a copy with NaN rows removed from just this column

players_df.dropna(inplace=True)   # removes any ROW with a NaN in ANY column, permanently
print(players_df)


# =========================================================================
# 16. ADDING, REMOVING, AND CHANGING COLUMNS
# =========================================================================

# Add a new column from a Series (values matched up by position/index).
# If the new Series is shorter, the extra rows automatically become NaN.
newcolumn = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 5, 4, 3, 3, 2, 2, 12, 2, 3, 4, 5, 6, 76, 7, 8])
players_df['newcolumn'] = newcolumn
print(players_df)

players_df['newcolumn'] = players_df['newcolumn'].fillna(10)   # fill any resulting gaps
print(players_df['newcolumn'])
print(players_df)

# Create a new column from existing columns (element-wise math)
players_df['product'] = players_df['GKRating'] * players_df['newcolumn']
print(players_df['product'])

players_df['productnew'] = 12          # assign a constant value to an entire new column
print(players_df)

players_df['staff'] = True               # assign a boolean value to an entire new column
print(players_df)
print(players_df['staff'].dtype)           # bool

players_df.drop('CDMRating', axis=1, inplace=True)   # axis=1 -> drop a COLUMN (not a row)
print(players_df)


# =========================================================================
# 17. MANIPULATING DATA -- SHUFFLING AND RESETTING THE INDEX
# =========================================================================

shuffled = players_df.sample(frac=1)   # frac=1 -> 100% of rows, but in random order
print(shuffled)

players_df = players_df.sample(frac=1)
players_df.reset_index(drop=True, inplace=True)   # drop=True discards the old, shuffled index
print(players_df)


# =========================================================================
# 18. TRANSFORMING COLUMN VALUES
# =========================================================================

# .apply() with a lambda -- apply a custom transformation to every value
players_df['Height'] = players_df['Height'].apply(lambda x: x / 100)   # convert cm to meters
print(players_df)

# Direct arithmetic on a whole column -- simpler when no custom logic is needed
players_df['Weight'] = players_df['Weight'] / 1000   # convert grams to kilograms
print(players_df)


if __name__ == "__main__":
    print("Pandas fundamentals script loaded and ran successfully.")
