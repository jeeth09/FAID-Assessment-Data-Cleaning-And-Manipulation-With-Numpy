# Data Cleaning and Manipulation with NumPy and Pandas

## Aim
To load a real-world Titanic dataset into a Pandas DataFrame, inspect its structure, handle missing values, duplicate records and incorrect data types, perform filtering, sorting, grouping and aggregation, and compare a NumPy vectorised calculation with an equivalent Python loop.

## Technologies Used
- Python 3
- NumPy
- Pandas
- Visual Studio Code

## Project Structure
```text
Data_Cleaning_NumPy_Pandas/
│
├── data/
│   └── titanic.csv
│
├── output/
│   ├── cleaned_titanic.csv
│   └── survival_summary.csv
│
├── main.py
├── requirements.txt
└── README.md
```

## Dataset
- **Dataset:** Titanic passenger dataset
- **Source:** https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv
- **Original records:** 891
- **Columns:** 15

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

The `requirements.txt` file contains:

```text
numpy
pandas
```

## Operations Performed

1. Loaded the Titanic CSV dataset into a Pandas DataFrame.
2. Inspected dataset shape, column names, data types and missing values.
3. Identified and removed duplicate records.
4. Converted selected columns to appropriate data types.
5. Handled missing values:
   - Numerical columns (`age`, `fare`): Median.
   - Categorical columns (`embarked`, `embark_town`): Mode.
   - `deck`: Filled with `"Unknown"`.
6. Filtered passengers based on survival status and passenger class.
7. Sorted passenger records by fare in descending order.
8. Grouped passengers by sex and calculated aggregate statistics.
9. Compared NumPy vectorised fare calculations with an equivalent Python loop.
10. Saved the cleaned dataset and survival summary as CSV files.

## NumPy Vectorisation and Python Loop

A 10% increase was calculated for each passenger fare using both methods.

**NumPy vectorised calculation:**
```python
fares = df["fare"].to_numpy()
vectorized_result = fares * 1.10
```

**Python loop calculation:**
```python
loop_result = []

for fare in fares:
    loop_result.append(fare * 1.10)
```

Both results were compared using:

```python
np.allclose(vectorized_result, loop_result)
```

Output:

```text
Both results are equal: True
```

## Execution

Run the program from the project directory:

```bash
python main.py
```

## Results

- Original dataset contained 891 records and 15 columns.
- Identified and removed 107 duplicate records.
- Final cleaned dataset contained 784 records.
- All missing values were handled successfully.
- Filtering, sorting, grouping and aggregation operations were completed.
- NumPy vectorised calculation and Python loop produced equivalent results.
- Both output CSV files were generated successfully.

## Output Files

| File | Description |
|---|---|
| `cleaned_titanic.csv` | Cleaned Titanic passenger dataset |
| `survival_summary.csv` | Survival statistics grouped by sex |

## Conclusion

The Titanic dataset was successfully cleaned and manipulated using NumPy and Pandas. Missing values, duplicate records and data types were handled, and data analysis operations were performed. The experiment also demonstrated the equivalence of NumPy vectorisation and a Python loop for the same calculation.