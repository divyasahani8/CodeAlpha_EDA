import pandas as pd

# Load the dataset
df = pd.read_csv("CodeAlpha_EDA/books.csv")

# Display first 5 rows
print("\n===== FIRST 5 BOOKS =====")
print(df.head())

# Dataset size
print("\n===== DATASET SIZE =====")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Column names
print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

# Data types
print("\n===== DATA TYPES =====")
print(df.dtypes)

# Missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Duplicate rows
print("\n===== DUPLICATES =====")
print("Duplicate rows:", df.duplicated().sum())

# Statistical summary
print("\n===== STATISTICAL SUMMARY =====")
print(df.describe())

# Average price
print("\n===== AVERAGE BOOK PRICE =====")
print("Average Price: £", round(df["Price"].mean(), 2))

# Most expensive book
print("\n===== MOST EXPENSIVE BOOK =====")
most_expensive = df.loc[df["Price"].idxmax()]
print(most_expensive["Book Name"], "-> £", most_expensive["Price"])

# Cheapest book
print("\n===== CHEAPEST BOOK =====")
cheapest = df.loc[df["Price"].idxmin()]
print(cheapest["Book Name"], "-> £", cheapest["Price"])

# Rating distribution
print("\n===== RATING DISTRIBUTION =====")
print(df["Rating"].value_counts())

# Availability distribution
print("\n===== AVAILABILITY =====")
print(df["Availability"].value_counts())

# ===== ADDITIONAL EDA ANALYSIS =====

# Average price by rating
print("\n===== AVERAGE PRICE BY RATING =====")
avg_price_rating = df.groupby("Rating")["Price"].mean().sort_values(ascending=False)
print(avg_price_rating.round(2))


# Number of books by rating
print("\n===== BOOKS BY RATING =====")
rating_counts = df["Rating"].value_counts()
print(rating_counts)


# Price range
print("\n===== PRICE RANGE =====")
price_range = df["Price"].max() - df["Price"].min()
print("Price Range: £", round(price_range, 2))


# Books above average price
print("\n===== BOOKS ABOVE AVERAGE PRICE =====")
above_average = df[df["Price"] > df["Price"].mean()]
print("Number of books above average:", len(above_average))


# Books below average price
print("\n===== BOOKS BELOW AVERAGE PRICE =====")
below_average = df[df["Price"] < df["Price"].mean()]
print("Number of books below average:", len(below_average))


# Top 10 most expensive books
print("\n===== TOP 10 MOST EXPENSIVE BOOKS =====")
top_10_expensive = df.nlargest(10, "Price")[["Book Name", "Price"]]
print(top_10_expensive.to_string(index=False))