# CodeAlpha EDA Project

## Project Overview

This project was completed as part of the CodeAlpha Data Analytics Internship.

The objective of this project is to perform Exploratory Data Analysis (EDA) on a book dataset collected through web scraping.

The analysis focuses on understanding book prices, ratings, availability, data quality, and patterns within the dataset.

## Dataset

The dataset contains information about 200 books collected from the Books to Scrape website.

### Features

- Book Name
- Price
- Availability
- Rating
- URL

## Technologies Used

- Python
- Pandas
- VS Code

## EDA Process

The following analysis was performed:

1. Loaded the dataset using Pandas.
2. Examined the first few records.
3. Checked dataset size and structure.
4. Identified column names and data types.
5. Checked for missing values.
6. Checked for duplicate records.
7. Generated statistical summaries.
8. Calculated average book price.
9. Identified the cheapest and most expensive books.
10. Analyzed rating distribution.
11. Calculated average price by rating.
12. Identified books above and below the average price.

## Key Findings

- Total books analyzed: 200
- Total features: 5
- Missing values: 0
- Duplicate records: 0
- Average book price: £34.80
- Minimum book price: £10.16
- Maximum book price: £59.64
- Price range: £49.48
- Books above average price: 104
- Books below average price: 96
- All 200 books were listed as in stock.

## Rating Analysis

| Rating | Number of Books | Average Price |
|-------|----------------:|--------------:|
| One | 49 | £34.59 |
| Two | 41 | £33.74 |
| Three | 35 | £36.19 |
| Four | 38 | £34.90 |
| Five | 37 | £34.82 |

The analysis shows that one-star books were the most common in the dataset, while three-star books had the highest average price.

## Project Structure

```text
CodeAlpha_EDA
│
├── eda.py
├── books.csv
└── README.md