# Révision Python — `revision.py`

> **Contenu :** Chapter 1 & 2 (Python Basics, Numpy, Matplotlib, Pandas) · Chapter 3 (Statistics, Seaborn, Anova) · 3.2 Correlation · 3.3 Anova.
> Les 4 images du cours sont redessinées en texte (DataFrame, Type of Data, Boxplot, Seaborn plots).

---

## Chapter 1 and 2: Python Basics, Numpy, Matplotlib, Pandas

> Tout le code de ce chapitre se trouve dans la fonction `def chapter_1_and_2():`. Ici il est désindenté pour être plus lisible.
> L'appel est commenté à la fin du chapitre : `# chapter_1_and_2()`.

### Index in list

```python
letters = ['a', 'b', 'c', 'd', 'e', 'f']

print(letters)
print(letters[0]) # This line prints the first element of the list letters, which is 'a'.
print(letters[-1]) # This line prints the last element of the list letters, which is 'f'.
print(letters[-3]) # This line prints the third-to-last element of the list letters, which is 'd'.
print(letters[1:3]) # This line prints a slice of the list letters, starting from index 1 (inclusive) to index 3 (exclusive), which gives ['b', 'c'].
print(letters[:4]) # This line prints a slice of the list letters, starting from the beginning of the list (index 0) to index 4 (exclusive), which gives ['a', 'b', 'c', 'd'].
print(letters[3:]) # This line prints a slice of the list letters, starting from index 3 (inclusive) to the end of the list, which gives ['d', 'e', 'f'].
print(letters[::-1]) # This line prints a slice of the list letters, starting from the end of the list and moving backwards to the beginning, which gives ['f', 'e', 'd', 'c', 'b', 'a'].
print(letters[-2])
```

### List management in Python

```python
l1 = [1, 3.14, "Hello", True]
print(l1)

l1[0] = 2 # Replace the first element of the existing list.
print(l1)

l1 = l1 + ["World", 5] # Same as extend.
print(l1)

l1.extend([51, 52, 53]) # Extend the list with multiple elements
print(l1)

l1.append([1, 2, 3]) # Add this list at the end of the existing list. (List in list)
print(l1)

l1 = ["New first element"] + l1 # Add a new first element
print(l1)

l1.remove("World") # Remove an element by it value. If the value is not found, it raises a ValueError.
print(l1)

l1.pop(-1) # Remove an element by its index. Index is same as the list.
print(l1)

l1.clear() # Remove all elements from the list.
print(l1)
```

### Dict

```python
data = {
    'country': 'USA',
    'product_category': 'mobile',
    'brand': 'Apple',
    'year_of_manufacture': 2015
}

print(data)

print(data['country']) # Accessing a value by its key

data['year_repaired'] = 2018 # Adding a new key-value pair
print(data)

data['product_category'] = 'laptop' # Updating an existing key-value pair
print(data)

del data['year_of_manufacture']
print(data)
```

### Booleans

```python
# not / and / or

a = 6
b = 7
c = 42

print(a == 6)
print(a != 6)
print(a==6 and b == 7)
print(a==6 and b == 20321)
print(a==6 or b == 10)
print(not c == 42)
```

### Conditionals

```python
# <, >, <=, >=, ==, !=

age = 4

if age > 18:
    print("You are an adult.")
elif age == 18:
    print("You are just an adult.")
else:
    print("You are a minor.")   # Output because age is less than 18 and different than 18.
```

### For loop

```python
for x in l1:

    print(x) # Will print each element of the list l1, one by one.

# range(n): The end value is excluded. The start value is 0 by default. The step value is 1 by default. ==> 0 to n - 1

for i in range(5):

    print(i) # Will print 0, 1, 2, 3, 4

for i in range (1, 10): # Start value is 1, end value is 10 (excluded), step value is 1 by default.

    print(i) # Will print 1, 2, 3, 4, 5, 6, 7, 8, 9

for i in range(1, 10, 2): # Start value is 1, end value is 10 (excluded), step value is 2.

    print(i) # Will print 1, 3, 5, 7, 9 (odd numbers between 1 and 10 (excluded)).

compacted_list = [i**2 for i in range(5)]
print(compacted_list) # [0, 1, 4, 9, 16]
```

### Numpy basics

```python
import numpy as np

print(np.array([1, 2, 3])) # Create a numpy array from a list. ==> A vector.

print(np.array([[1, 2, 3], [4, 5, 6]])) # Create a numpy array from a list of lists. ==> A matrix.

print("---")

print(np.linspace(10, 25, 5)) # Create a numpy array with 5 evenly spaced values between 10 and 25 (inclusive).

print(np.arange(10, 25, 5)) # Create a numpy array with values starting from 10 to 25 (excluded) with a step of 5.

a = np.array([[1, 2, 3], [4, 5, 6]])
```

### Matplotlib basics

```python
import os
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100) # Create an array of 100 evenly spaced values between 0 and 10 (inclusive).
y = x**2

plt.figure()

plt.plot(x, y, color="r") # Create a line plot with x values and y values. # 3rd arugment can be: r* pour des étoiles rouges.

plt.title("Line plot") # Set the title of the plot.
plt.xlabel("X-axis") # Set the label for the x-axis.
plt.ylabel("Y-axis") # Set the label for the y-axis.
plt.grid()
plt.savefig(os.getcwd() + "/plot.png") # Save the plot as a PNG file named "plot.png". (If plt.show() is used, this line should be placed before plt.show()).
# plt.show() # Display the plot. (Not necessary if you are using Jupyter Notebook).
```

### Pandas series

```python
import pandas as pd
import numpy as np

# Pandas library provides data structures and data analysis tools for Python. It is built on top of NumPy and is designed for working with structured data.

# 1 - Build a Basic series:

list_of_element = np.array([3, -5, 7, 4])

s1 = pd.Series(list_of_element) # Create a pandas Series from a NumPy array.

print(s1)

# 2 - Build a series with a custom index

labels = ['a', 'b', 'c', 'd']

s2 = pd.Series(list_of_element, index = labels) # Create a pandas Series from a NumPy array with custom index labels.

print(s2)

# 3 - Build a series from a dictionary:

dict_of_element = {'firstname': 'Zak', 'lastname': 'Smith', 'age': 30, 'city': 'New York'}

s3 = pd.Series(dict_of_element) # Create a pandas Series from a dictionary.

print(s3)
```

### Pandas dataframe

**Structure d'un DataFrame** (image `02_Dataframe.png`) :

```text
                     ┌─────────┬───────────┬────────────┐
  Columns  →         │ Country │ Capital   │ Population │
                     └─────────┴───────────┴────────────┘
               ┌───┐ ┌─────────┬───────────┬────────────┐
               │ 0 │ │ Belgium │ Brussels  │ 11190846   │
  Index  →     │ 1 │ │ India   │ New Delhi │ 1303171035 │
               │ 2 │ │ Brazil  │ Brasilia  │ 207847528  │
               └───┘ └─────────┴───────────┴────────────┘
```

```python
# ! NB: df[0] => First column of the DataFrame, df['country'] => Column with name 'country', df.loc['row1'] => Row with index 'row1', df.iloc[0] => First row of the DataFrame.
# ! NB: axis=0 => Row, axis=1 => Column
# ! NB: ascending=False => Sort in descending order (100000 to 0) head return bigger. ascending=True => Sort in ascending order (0 to 100000) head return smaller.

# 4 - Build a DataFrame from a dictionary of lists:

# DataFrame is a 2-dimensional labeled data structure with columns of potentially different types. It is similar to a spreadsheet or SQL table, or a dict of Series objects.

data = {
    'country': ['USA', 'Canada', 'Germany', 'UK', 'France'],
    'capital': ['Washington, D.C.', 'Ottawa', 'Berlin', 'London', 'Paris'],
    'population': [331002651, 37742154, 83783942, 67886011, 65273511]
}

df = pd.DataFrame(data) # Create a pandas DataFrame from a dictionary of lists.

print(df)

# ! NB: df[0] => First column of the DataFrame, df['country'] => Column with name 'country', df.loc['row1'] => Row with index 'row1', df.iloc[0] => First row of the DataFrame.

print("---")

df = pd.DataFrame(data, index=['row1', 'row2', 'row3', 'row4', 'row5']) # Create a pandas DataFrame from a dictionary of lists with custom index labels.

print(df) # Index labels are now 'row1', 'row2', 'row3', 'row4', 'row5' instead of 0, 1, 2, 3, 4.
```

```python
# 5 - Accessing data in a DataFrame:

# 5.1 - Get all rows for a specified column:

print(df['country']) # This line prints the column with name 'country'.
print("---")

# 5.2 - Get all rows for multiple columns: df[['a', 'b']]

print(df[['country', 'capital']]) # This line prints the columns with names 'country' and 'capital'.
print("---")

# 5.3 - Get a specific row by its index:

print(df.loc['row1']) # We neeed to use the exact index label otherwise it will raise a KeyError. This line prints the row with index label 'row1'.
print(df.loc['row3', 'country']) # This line prints the value in the 'Country' column of the row with index label 'row3'.
print("---")

# 5.4 - Get a specific row by its integer position:

print(df.iloc[0]) # This line prints the first row of the DataFrame.
print("---")
print(df.iloc[-1]) # This line prints the last row of the DataFrame.
print("---")
print(df.iloc[1:4]) # This line prints the rows from index 1 (inclusive) to index 4 (exclusive) of the DataFrame.

#### Rows/Column by labels => df.loc['row', 'column']
#### Rows/Column by integer position => df.iloc[row_index, column_index]

# 5.5 - Update a specific value in the DataFrame:

print("---")
df.at['row1', 'country'] = 'United States' # Update the value in the 'Country' column of the row with index label 'row1'.
print(df)

# 5.6 - Add a column to the DataFrame:

df['area'] = [9833517, 9984670, 357022, 243610, 551695] # Add a new column 'Area' to the DataFrame. (Exact same number of elements as the number of rows in the DataFrame)

# 5.7 - Add a new column to the DataFrame based on existing columns + Computing dataframe column values.

df['density'] = df['population'] / df['area']

# 5.8 - Delete a row:

df.drop('row1', axis=0)

# 5.9 - Delete a column:

df.drop('capital', axis=1)
```

```python
# 5.10 - Read a CSV file into a DataFrame:

csv_df = pd.read_csv('COURSE/EXERCICE/CSV/05_ComputerSalesNA.csv') #, sep=';' if the separator is not a comma.

# 5.11 - Save a DataFrame to a CSV file:

df.to_csv('result.csv', index=False)            # Save the DataFrame to a CSV file named 'result.csv' without the index column.
df.to_csv('result_with_index.csv', index=True)  # Save the DataFrame to a CSV file named 'result_with_index.csv' with the index column.

# 5.12 - Display / Selection in a DataFrame:

print("...")

# row
print(csv_df.head())    # Display the first 5 rows of the DataFrame (arg=Nmbr of row):

print("...")

# row
print(csv_df.tail())    # Display the last 5 rows of the DataFrame (arg=Nmbr of row).

print("...")

# column
print(csv_df.count()) # Column name / Count

print("...")

# column
print(csv_df.info()) # Index / Columns / Non-Null Count / Dtype

print("...")

#row
print(csv_df[:2])

print("...")

# row
print(csv_df.iloc[9:15])

print("zzz")

# ascending=False => Sort in descending order (100000 to 0) head return bigger.
# ascending=True => Sort in ascending order (0 to 100000) head return smaller.
# by => str / list of str => Column name(s) to sort by. If tie in the first column, it will sort by the second column, and so on.

print(csv_df.sort_values(by=['Sale Price', 'Year'], ascending=False).head(5))
```

```python
# 5.13 - Handling missing values in a DataFrame:

# csv_df.fillna(0, inplace=True) # Fill missing values with 0 in the DataFrame. inplace=True modifies the original DataFrame.
csv_df['Profit'] = csv_df['Profit'].fillna(csv_df['Profit'].mean()) # Fill missing values in the 'Profit' column with the mean of the 'Profit' column.
csv_df = csv_df.fillna(value=0.0) # Fill missing values with the mean of the column in the DataFrame. inplace=True modifies the original DataFrame.

print(csv_df.info())

# 5.14 - Remove missing values in a DataFrame:

csv_df = csv_df.dropna() # Remove rows with missing values in the DataFrame. inplace=True modifies the original DataFrame.
csv_df = csv_df.dropna(axis=1) # Remove rows with missing values in the 'Profit' column of the DataFrame. inplace=True modifies the original DataFrame.

# 5.15 - Drop a column from a DataFrame:

csv_df = csv_df.drop(columns=['Profit']) # Remove the 'Profit' column from the DataFrame. inplace=True modifies the original DataFrame.
```

```python
# 5.16 - Advanced sorting and filtering in a DataFrame:

print("SSS")

# Count the occurrences of each unique value in the 'Product Type' column of the DataFrame.

print(csv_df['Product Type'].value_counts())

print("SSSS")

# Count the occurrences of each unique value in the 'Product Type' column of the DataFrame and normalize the counts to get proportions.

print(csv_df['Product Type'].value_counts(normalize=True))

print("SSSSS")

# Count the occurrences of each unique value in the 'Product Type' column of the DataFrame, normalize the counts to get proportions, and display the top 5 most common values.

print(csv_df['Product Type'].value_counts(ascending=True))

print("INCUBED")

print(csv_df[csv_df['Product Type'] == 'Laptop'].index)

print("...")

print(csv_df[csv_df['Product Type'] == 'Laptop']['Sale Price']) # Filter the DataFrame to show only rows where the 'Product Type' column is equal to 'Laptop'.*

print("...")

# Number of customers that bough a speicfic product:

print(csv_df[csv_df['Product Type'] == 'Laptop']['Product Type'].count())

# chapter_1_and_2()
```

---

## Chapter 3: Statistics, Seaborn, Anova

```python
# Nombre de slide restantes : 31 + 36

def chapter_3():

    pass
```

### Vocabulary

- **Quantitative data:** Numerical data that can be measured and expressed using numbers. It can be further categorized into discrete and continuous data. Examples of quantitative data include age, height, weight, temperature, and income.
- **Qualitative data:** Non-numerical data that can be categorized based on attributes or qualities. It is often represented using labels, names, or categories rather than numerical values. Examples of qualitative data include colors, gender, types of animals, and product categories.

**Review – Type of Data** (image `03_type_of_data.png`) :

```text
                                             ┌───────────┐
                                             │    DATA   │
                                             └─────┬─────┘
                         ┌─────────────────────────┴─────────────────────────┐
                         ▼                                                   ▼
            ┌─────────────────────────┐                         ┌─────────────────────────┐
            │        NUMERICAL        │                         │       CATEGORICAL       │
            │     Made of numbers     │                         │      Made of words      │
            │  Age, weight, number of │                         │   Eye colour, gender,   │
            │   children, shoe size   │                         │  blood type, ethnicity  │
            └────────────┬────────────┘                         └────────────┬────────────┘
            ┌────────────┴────────────┐                         ┌────────────┴────────────┐
            ▼                         ▼                         ▼                         ▼
┌───────────────────────┐ ┌───────────────────────┐ ┌───────────────────────┐ ┌───────────────────────┐
│       CONTINUOUS      │ │        DISCRETE       │ │        ORDINAL        │ │        NOMINAL        │
│    Infinite options   │ │     Finite options    │ │  Data has a hierarchy │ │ Data has no hierarchy │
│   Age, weight, blood  │ │  Shoe size, number of │ │     Pain severity,    │ │      Eye colour,      │
│        pressure       │ │        children       │ │  satisfaction rating, │ │ dog breed, blood type │
│                       │ │                       │ │          mood         │ │                       │
└───────────────────────┘ └───────────────────────┘ └───────────────────────┘ └───────────────────────┘
```

- **Mean = Moyenne**
    - Sample mean = Moyenne d'un échantillon
    - Population mean = Moyenne d'une population
    - => Avantage : La moyenne est facile à calculer et à comprendre. Elle est également utile pour comparer différents ensembles de données.
    - => Inconvénient : La moyenne peut être influencée par les valeurs extrêmes (outliers) et ne reflète pas toujours la distribution des données.
- **Median = Médiane**
    - => Avantage : La médiane est moins sensible aux valeurs extrêmes que la moyenne (outliers).
    - => Inconvénient : La médiane peut être plus difficile à calculer et à comprendre que la moyenne.
- **Outliers = Valeurs aberrantes**
- **Quartiles = Quartiles**
    - Description: Les quartiles sont des valeurs qui divisent un ensemble de données en quatre parties égales. (Q1 = 25%, Q2 = 50%, Q3 = 75%).
    - Utilisation: Ils sont utilisés pour décrire la distribution des données et identifier les valeurs extrêmes (outliers). Les quartiles sont souvent utilisés en conjonction avec la médiane pour résumer les données.
- **Percentiles = Percentiles**
    - Description: Les percentiles sont des valeurs qui divisent un ensemble de données en 100 parties égales. (P1 = 1%, P2 = 2%, ..., P99 = 99%).
- **spread = Étendue**
    - Description: L'étendue est la différence entre la valeur maximale et la valeur minimale d'un ensemble de données. Elle mesure la dispersion des données.
- **variability = Variabilité**
    - Description: La variabilité est une mesure de la dispersion des données autour de la moyenne. Elle peut être mesurée à l'aide de l'écart type, de la variance ou de l'étendue.
- **standard deviation = Écart type**
    - Description: L'écart type est une mesure de la dispersion des données autour de la moyenne. Il est calculé comme la racine carrée de la variance. Un écart type élevé indique que les données sont dispersées, tandis qu'un écart type faible indique que les données sont concentrées autour de la moyenne.
- **Correlation = Corrélation**
    - Description: La corrélation est une mesure de la relation entre deux variables. Elle peut être positive (les deux variables augmentent ensemble), négative (une variable augmente tandis que l'autre diminue) ou nulle (aucune relation entre les variables). La corrélation est souvent mesurée à l'aide du coefficient de corrélation de Pearson.

### 1. Compute a statistic

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Compute a statistic (mean, median, mode, variance, standard deviation) for a given dataset using Python:

df = pd.read_csv('COURSE/EXERCICE/CSV/05_ComputerSalesNA.csv')

df['Profit'] = df['Profit'].dropna()

print("...")
print(df)
print("...")
print(df['Profit'].min())
print("...")
print(df['Profit'].max())
print("...")
print(df['Profit'].std())       # # std() calcule l'écart-type d'échantillon (ddof=1) : Il mesure la dispersion
print("...")
print(df['Profit'].var())
print("...")
print(df['Profit'].describe())
print("...")
print(df.describe())
print("...")
print(df['Sale ID'].cumsum())  # Somme cumulée : total des Sale ID jusqu'à chaque ligne.
print("...")
print(df.describe(include='all')) # Inclut toutes les colonnes, y compris les colonnes non numériques.
print("...")
print(df.groupby('Product Type').describe()['Profit'])
# count() / head() / info() / describe()
```

### 2. Barplot with seaborn

```python
# 2. Barplot with seaborn:

import seaborn as sns
import matplotlib.pyplot as plt

df = pd.DataFrame({
    'Region': ['North', 'North', 'South', 'East', 'West', 'South', 'East', 'West', 'North', 'South'],
    'Product': ['A', 'B', 'A', 'C', 'B', 'C', 'A', 'C', 'C', 'B'],
    'Revenue': [200, 220, 180, 150, 300, 130, 190, 170, 210, 160],
    'Units_Sold': [20, 25, 18, 15, 30, 13, 19, 17, 21, 16]
})

plt.figure(figsize=(10, 6))
sns.barplot(data=df, x='Region', y='Revenue', hue='Product')
plt.title('Revenue by Region and Product')
plt.ylabel('Revenue ($)')
# plt.show()
```

> **What is hue?**
>
> In Seaborn, hue means color grouping.
>
> ➢ It lets you split your data into subgroups and color them differently in the same plot.<br>
> ➢ This helps you compare patterns across an extra categorical variable.
>
> Think of hue as adding a third dimension (besides x and y) using color

### 3. Boxplot with seaborn

**Lecture d'un boxplot** (image `04_Boxplot.png`) :

```text
                      lower                                   upper
     min           quartile Q1            median           quartile Q3           max
      │                 ┌───────────────────┬───────────────────┐                 │
      ├─────────────────┤                   │                   ├─────────────────┤
      │                 └───────────────────┴───────────────────┘                 │
```

```python
# 3. Boxplot with seaborn:

plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='Region', y='Units_Sold')
plt.title('Units Sold by Region')
plt.ylabel('Number of Units Sold')
# plt.show()
```

### 4. Line plot with seaborn

```python
# 4. Line plot with seaborn:

plt.figure(figsize=(10, 6))
sns.lineplot(data=df, x='Region', y='Units_Sold', hue='Product')
plt.title('Total Units Sold by Region and Product')
plt.ylabel('Total Units Sold')
# plt.show()
```

### 5. Countplot, Pairplot & Catplot with seaborn

```python
# 5. Countplot with seaborn:

plt.figure(figsize=(10, 6))
sns.countplot(data=df, x='Region')
# plt.show()

# Le pairplot crée une grille de nuages de points pour chaque paire
# de colonnes numériques du DataFrame df.
# Sur la diagonale, des histogrammes montrent la distribution de chaque
# colonne : sa forme, son étendue et son asymétrie.
# L’échelle numérique de l’axe Y des histogrammes n’est pas significative
# et doit être ignorée.

plt.figure(figsize=(10, 6))
sns.pairplot(data=df, hue = 'Product')
# plt.show()

cs_df = pd.read_csv('COURSE/EXERCICE/CSV/05_ComputerSalesNA.csv')

plt.figure(figsize=(10, 6))
sns.pairplot(cs_df, hue = "Sex")
# plt.show()

print(cs_df.head())

plt.figure(figsize=(10, 6))
sns.catplot(data=cs_df, x='Product Type', y='Sale Price', hue='Sex')
# plt.show()
```

---

## Chapter 3.2: Correlation

```python
# ! Correlation is a statistical measure that describes the strength and direction of a relationship between two variables.

# It ranges from -1 to 1
# The most common type is the Pearson correlation coefficient, which measures linear relationships between continuous variables.
# Correlation does not imply causation — just because two variables are correlated doesn't mean one causes the other.

# Interpreting a coefficient of correlation between X & Y USING: HEATMAP:

numeric_df = cs_df.select_dtypes(include=['number']) # Select only numeric columns from the DataFrame.

plt.figure(figsize=(10, 6))
sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.xlabel('X Variables')
plt.ylabel('Y Variables')
# plt.show()

# If:

    # Close to 1: Strong positive correlation between X and Y. As X increases, Y tends to increase.
    # Close to -1: Strong negative correlation between X and Y. As X increases, Y tends to decrease.

    # ! NB: Verify that the correlation is logic: EX: 0.94 between Sale ID & Year is not logic because Sale ID is a unique identifier and should not have a strong correlation with Year.

# Include 05_Resume_Searborn_Plots_image.png
```

**List of popular Seaborn plots** (image `05_Resume_Searborn_Plots_image.png`) :

| Seaborn Function | Use Case | Annotation (slide) |
|---|---|---|
| `scatterplot()` | Visualize relationship between two numeric variables. | → Numerical Vs Numerical |
| `lineplot()` | Show trends over time or a continuous variable. | → Numerical Vs Numerical (continuous) |
| `histplot()` | Show distribution of a single variable. | → Numerical |
| `kdeplot()` | Show smooth estimate of the distribution (density curve). | |
| `boxplot()` | Show distribution summary (median, quartiles, outliers). | → Numerical |
| `violinplot()` | Show distribution shape + summary statistics. | |
| `barplot()` | Compare categorical groups using aggregate statistics (e.g. mean). | |
| `countplot()` | **Count observations in categorical groups.** | ☐ encadré sur la slide |
| `heatmap()` | Visualize matrices of numbers, e.g. correlation matrix. | → Numerical Vs Numerical |
| `pairplot()` | Explore relationships between all variable pairs in a DataFrame. | → Numerical Vs Numerical |
| `catplot()` | **Flexible way to combine categorical plots (e.g. box, bar, strip) with faceting.** | ☐ encadré sur la slide |

```python
print("//////////////////")
```

---

## Chapter 3.3: Anova

```python
# if p_value < 0.05: reject the null hypothesis (H0) and conclude that there is a significant difference between the groups. Do the tukey test to find out which groups are different from each other.
# if p_value >= 0.05: fail to reject the null hypothesis (H0) and conclude that there is not enough evidence to suggest a significant difference between the groups.

import statsmodels.api as sm
from statsmodels.formula.api import ols

bank_df = pd.read_csv('COURSE/EXERCICE/CSV/01_bank.csv')

model = ols('duration ~ C(education)', data=bank_df).fit() # Fit an ANOVA model to the data, where 'duration' is the dependent variable and 'education' is the independent variable (categorical).
anova_table = sm.stats.anova_lm(model, typ=2) # Perform ANOVA on the fitted model and create an ANOVA table.

print(anova_table) # Print the ANOVA table, which includes the sum of squares, degrees of freedom, F-statistic, and p-value for the model.

# We use typ=2:

# Type I Sequential sum of squares: order matters (first variable gets credit first).
# Type II Measures each variable after all others, but ignores interactions. Good when there's no interaction between variables.
# Type III Measures each variable after all others, including interactions. Often used in factorial designs or unbalanced data.

# PR(>F) == 0.1825, so p_value = 0.1825 > 0.05, we fail to reject the null hypothesis (H0) and conclude that there is not enough evidence to suggest a significant difference in duration between different education levels.
```
