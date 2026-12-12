############################################################################
# Chapter 1 and 2: Python Basics, Numpy, Matplotlib, Pandas
############################################################################

def chapter_1_and_2():

    #########################################################
    # Index in list
    #########################################################

    letters = ['a', 'b', 'c', 'd', 'e', 'f']

    print(letters)
    print(letters[0]) # This line prints the first element of the list letters, which is 'a'. 
    print(letters[-1]) # This line prints the last element of the list letters, which is 'f'.
    print(letters[-3]) # This line prints the third-to-last element of the list letters, which is 'd'.
    print(letters[1:3]) # This line prints a slice of the list letters, starting from index 1 (inclusive) to index 3 (exclusive), which gives ['b', 'c'].
    print(letters[:4]) # This line prints a slice of the list letters, starting from the beginning of the list (index 0) to index 4 (exclusive), which gives ['a', 'b', 'c', 'd'].
    print(letters[3:]) # This line prints a slice of the list letters, starting from index 3 (inclusive) to the end of the list, which gives ['d', 'e', 'f'].
    print(letters[::-1]) # This line prints a slice of the list letters, starting from the end of the list and moving backwards to the beginning, which gives ['f', 'e', 'd', 'c', 'b', 'a'].

    #########################################################
    # List management in Python
    #########################################################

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

    #########################################################
    # Dict:
    #########################################################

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

    #########################################################
    # Booleans:
    #########################################################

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

    #########################################################
    # Conditionals:
    #########################################################

    # <, >, <=, >=, ==, !=

    age = 4

    if age > 18:
        print("You are an adult.")
    elif age == 18:
        print("You are just an adult.")
    else:
        print("You are a minor.")   # Output because age is less than 18 and different than 18.

    #########################################################
    # For loop:
    #########################################################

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

    #########################################################
    # Numpy basics:
    #########################################################

    import numpy as np

    print(np.array([1, 2, 3])) # Create a numpy array from a list. ==> A vector.

    print(np.array([[1, 2, 3], [4, 5, 6]])) # Create a numpy array from a list of lists. ==> A matrix.

    print("---")

    print(np.linspace(10, 25, 5)) # Create a numpy array with 5 evenly spaced values between 10 and 25 (inclusive).

    print(np.arange(10, 25, 5)) # Create a numpy array with values starting from 10 to 25 (excluded) with a step of 5.

    a = np.array([[1, 2, 3], [4, 5, 6]])

    #########################################################
    # Matplotlib basics:
    #########################################################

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


    #########################################################
    # Pandas series:
    #########################################################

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

    #########################################################
    # Pandas dataframe:
    #########################################################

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

chapter_1_and_2()

############################################################################
# Chapter 3: Statistics, Seaborn, Anova.    
############################################################################

# Nombre de slide restantes : 31 + 36

"""
Vocabulary:

    # ? Quantitative data: Numerical data that can be measured and expressed using numbers. It can be further categorized into discrete and continuous data. Examples of quantitative data include age, height, weight, temperature, and income.
    # ? Qualitative data: Non-numerical data that can be categorized based on attributes or qualities. It is often represented using labels, names, or categories rather than numerical values. Examples of qualitative data include colors, gender, types of animals, and product categories.

    - Mean = Moyenne

        - Sample mean = Moyenne d'un échantillon
        - Population mean = Moyenne d'une population

        => Avantage : La moyenne est facile à calculer et à comprendre. Elle est également utile pour comparer différents ensembles de données.
        => Inconvénient : La moyenne peut être influencée par les valeurs extrêmes (outliers) et ne reflète pas toujours la distribution des données.

    - Median = Médiane

        => Avantage : La médiane est moins sensible aux valeurs extrêmes que la moyenne (outliers).
        => Inconvénient : La médiane peut être plus difficile à calculer et à comprendre que la moyenne.
        
    - Outliers = Valeurs aberrantes

    - Quartiles = Quartiles

        - Description: Les quartiles sont des valeurs qui divisent un ensemble de données en quatre parties égales. (Q1 = 25%, Q2 = 50%, Q3 = 75%).
        - Utilisation: Ils sont utilisés pour décrire la distribution des données et identifier les valeurs extrêmes (outliers). Les quartiles sont souvent utilisés en conjonction avec la médiane pour résumer les données.

    - Percentiles = Percentiles

        - Description: Les percentiles sont des valeurs qui divisent un ensemble de données en 100 parties égales. (P1 = 1%, P2 = 2%, ..., P99 = 99%).

    - spread = Étendue

        - Description: L'étendue est la différence entre la valeur maximale et la valeur minimale d'un ensemble de données. Elle mesure la dispersion des données.
    
    - variability = Variabilité

        - Description: La variabilité est une mesure de la dispersion des données autour de la moyenne. Elle peut être mesurée à l'aide de l'écart type, de la variance ou de l'étendue.

    - standard deviation = Écart type

        - Description: L'écart type est une mesure de la dispersion des données autour de la moyenne. Il est calculé comme la racine carrée de la variance. Un écart type élevé indique que les données sont dispersées, tandis qu'un écart type faible indique que les données sont concentrées autour de la moyenne.

    - Correlation = Corrélation

        - Description: La corrélation est une mesure de la relation entre deux variables. Elle peut être positive (les deux variables augmentent ensemble), négative (une variable augmente tandis que l'autre diminue) ou nulle (aucune relation entre les variables). La corrélation est souvent mesurée à l'aide du coefficient de corrélation de Pearson.

"""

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

# 2. Barplot with seaborn:

import seaborn as sns
import matplotlib.pyplot as plt

df = pd.DataFrame({
    'Region': ['North', 'North', 'South', 'East', 'West', 'South', 'East', 'West', 'North', 'South'],
    'Product': ['A', 'B', 'A', 'C', 'B', 'C', 'A', 'C', 'C', 'B'],
    'Revenue': [200, 220, 180, 150, 300, 130, 190, 170, 210, 160],
    'Units_Sold': [20, 25, 18, 15, 30, 13, 19, 17, 21, 16]
})

# plt.figure(figsize=(10, 6))
# sns.barplot(data=df, x='Region', y='Revenue', hue='Product')
# plt.title('Revenue by Region and Product')
# plt.ylabel('Revenue ($)')
# plt.show()

"""
What is hue?

In Seaborn, hue means color grouping.

➢ It lets you split your data into subgroups and color them differently in the same plot.
➢ This helps you compare patterns across an extra categorical variable.

Think of hue as adding a third dimension (besides x and y) using color
"""

# 3. Boxplot with seaborn:

# plt.figure(figsize=(10, 6))
# sns.boxplot(data=df, x='Region', y='Units_Sold')
# plt.title('Units Sold by Region')
# plt.ylabel('Number of Units Sold')
# plt.show()

# 4. Line plot with seaborn:

# plt.figure(figsize=(10, 6))
# sns.lineplot(data=df, x='Region', y='Units_Sold', hue='Product')
# plt.title('Total Units Sold by Region and Product')
# plt.ylabel('Total Units Sold')
# plt.show()

# 5. Countplot with seaborn:

# plt.figure(figsize=(10, 6))
# sns.countplot(data=df, x='Region')
# plt.show()

# Le pairplot crée une grille de nuages de points pour chaque paire
# de colonnes numériques du DataFrame df.
# Sur la diagonale, des histogrammes montrent la distribution de chaque
# colonne : sa forme, son étendue et son asymétrie.
# L’échelle numérique de l’axe Y des histogrammes n’est pas significative
# et doit être ignorée.

# plt.figure(figsize=(10, 6))
# sns.pairplot(data=df, hue = 'Product')
# plt.show()

cs_df = pd.read_csv('COURSE/EXERCICE/CSV/05_ComputerSalesNA.csv')

# plt.figure(figsize=(10, 6))
# sns.pairplot(cs_df, hue = "Sex")
# plt.show()

print(cs_df.head())

# plt.figure(figsize=(10, 6))
# sns.catplot(data=cs_df, x='Product Type', y='Sale Price', hue='Sex')
# plt.show()

##########################
# Chapter 3.2: Correlation
##########################

# ! Correlation is a statistical measure that describes the strength and direction of a relationship between two variables.

# It ranges from -1 to 1:

# Add: 06_Correlation.png

# The most common type is the Pearson correlation coefficient, which measures linear relationships between continuous variables.
# Correlation does not imply causation — just because two variables are correlated doesn't mean one causes the other.

# Interpreting a coefficient of correlation between X & Y USING: HEATMAP:

numeric_df = cs_df.select_dtypes(include=['number']) # Select only numeric columns from the DataFrame.

# plt.figure(figsize=(10, 6))
# sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm')
# plt.title('Correlation Heatmap')
# plt.xlabel('X Variables')
# plt.ylabel('Y Variables')
# plt.show()

# If:

    # Close to 1: Strong positive correlation between X and Y. As X increases, Y tends to increase.
    # Close to -1: Strong negative correlation between X and Y. As X increases, Y tends to decrease.
    
    # ! NB: Verify that the correlation is logic: EX: 0.94 between Sale ID & Year is not logic because Sale ID is a unique identifier and should not have a strong correlation with Year.

# Include 05_Resume_Searborn_Plots_image.png

print("//////////////////")

##########################
# Chapter 3.3: Anova Test
##########################

# if p_value < 0.05: reject the null hypothesis (H0) and conclude that there is a significant difference between the groups. Do the tukey test to find out which groups are different from each other.
# if p_value >= 0.05: fail to reject the null hypothesis (H0) and conclude that there is not enough evidence to suggest a significant difference between the groups.

import statsmodels.api as sm
from statsmodels.formula.api import ols

bank_df = pd.read_csv('COURSE/EXERCICE/CSV/01_bank.csv')

model = ols('duration ~ C(education)', data=bank_df).fit() # Fit an ANOVA model to the data, where 'duration' is the dependent variable and 'education' is the independent variable (categorical).
anova_table = sm.stats.anova_lm(model, typ=2) # Perform ANOVA on the fitted model and create an ANOVA table.

print(anova_table) # Print the ANOVA table, which includes the sum of squares, degrees of freedom, F-statistic, and p-value for the model.

# 🔹Why use C(education)?

# In the formula 'duration ~ C(education)', the C() tells statsmodels
# to treat the variable education as categorical, even if:
# ➢ It’s stored as text (like “primary", “secondary", etc.), or
# ➢ It’s a number but represents categories, not actual numerical
# values (like 1 = Primary, 2 = Secondary...).
# 👉 Without C(), statsmodels might incorrectly treat education as a
# continuous numeric variable.

##########################

# We use typ=2:

# Type I Sequential sum of squares: order matters (first variable gets credit first).
# Type II Measures each variable after all others, but ignores interactions. Good when there's no interaction between variables.
# Type III Measures each variable after all others, including interactions. Often used in factorial designs or unbalanced data.

##########################

# Output:

# PR(>F) == 0.1825, so p_value = 0.1825 > 0.05, we fail to reject the null hypothesis (H0) 
# and conclude that there is not enough evidence to suggest a significant difference in duration between
# different education levels.




























print("//////////////////")
##########################
# Chapter 3.4: Tukey Test
##########################

# The output helps identify which group pairs have statistically significant
# differences in their means at α= 0.05.


from statsmodels.stats.multicomp import pairwise_tukeyhsd

tukey = pairwise_tukeyhsd(
    endog=bank_df['duration'],  # The dependent variable (response variable)
    groups=bank_df['marital'],  # The independent variable (categorical groups)
    alpha=0.05  # Significance level for the test
)

print(tukey.summary())  # Print the summary of the Tukey HSD test results.

# ! If 0 is outside the interval => "Reject = True" => There is a significant difference between the two groups.
# ! If 0 is inside the interval => "Reject = False" => There is no significant difference between the two groups.

# On regarde dans le summary pour chaque ligne : p-adj <= 0.05 & reject = True <=====> Significant differences of meandiff units. (x have a lower mean duration(variable2) than y)
# On regarde : meandiff: group2 - group1 = -31,4 & p-value < 0.05 => There is a significant difference between divorced and married individuals in term of duration. Married individuals have a (lower) mean duration by about 31.4 units.

##########################
# Chapter 3.5: Chi-Square Test
##########################

# The Chi-square test of independence checks whether two categorical variables are related or independent.

# Type of variables: Categorical VS Categorical
# Test goal: To determine if there is a significant association between two categorical variables.
# Data requirements: Count data (frequencies)
# Null hyptothesis (H0): The two categorical variables are independent (no association).

# Vocabulary:

# Chi2 statistics = How different the observed values are from expected (under independence)
    # 
# p-value = Probability the observed difference is due to chance.
    # Range: [0, 1]
    # p < 0.05: There is a statistically significant association between the variables.
    # p >= 0.05: we don't have evidence to say the variables are dependent.
# Degrees of freedom = Needed to compute the p-value. It depends on the number of categories in each variable.
    # Formula: df = (number of rows - 1) * (number of columns - 1)
# Expected frequencies = Hypothetical counts if the variables were not related

print("******************************")

import pandas as pd
from scipy.stats import chi2_contingency

data = {
    'Gender': ['Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Female', 'Male', 'Female', 'Male'],
    'Flavor': ['Chocolate', 'Vanilla', 'Strawberry', 'Chocolate', 'Vanilla', 'Vanilla', 'Strawberry', 'Chocolate', 'Vanilla', 'Strawberry'],
}

# 1) Create a contingency table (cross-tabulation) to summarize the counts of each combination of Gender and Flavor.

table = pd.crosstab(data['Gender'], data['Flavor'])

print(table)

chi2, p, dof, expected = chi2_contingency(table) # Perform the Chi-square test of independence on the contingency table.

print("Chi2 Statistic:", chi2) # Print the Chi-square statistic, which measures how much the observed counts deviate from the expected counts under independence.
print("p-value:", p) # Print the p-value, which indicates the probability of observing the data (or more extreme) if the null hypothesis of independence is true.
print("Degrees of Freedom:", dof) # Print the degrees of freedom, which is used to determine the critical value for the Chi-square distribution.
print("Expected Frequencies:", expected)
print(pd.DataFrame(expected, index=table.index, columns=table.columns))

# There is no strong association between gender and ice cream floavor preference in the sample.

# table = pd.crosstab(bank_df['job'], bank_df['deposit'])
# chi2, p, dof, expected = chi2_contingency(table)
# 378, 0.0000002741, 11  <=> significant: the job type and the subscription to a deposit are related (not independent).

print("###################################")

##########################
# Chapter 4: Predictive Modeling: Regression & Classification
##########################

############
# Chapter 4.1: Linear Regression base:
############

# A linear regression with 1 variable: y = ax + b is a statistical method used to model the relationship between a single independent variable (x) by fitting a linear equation to observed data. The goal is to find the best-fitting line that minimizes the sum of squared differences between the observed values and the predicted values.

# a > 0 <=> Vers le haut (de gauche à droite)
# a < 0 <=> Vers le bas (de gauche à droite)

# ---

# r²:

# The coefficient of determination r² is the proportion of variability of the dependent
# variable y accounted for or explained by the independent variable x

# r² = (coefficient of correlation r)²

# r² = 1 : prédiction parfaite.
# r² = 0 : le modèle ne fait pas mieux que prédire la moyenne.
# r² < 0 : le modèle fait pire que la moyenne. 

############
# Chapter 4.2.1: Linear Regression:
############

# 1. Data preparation
# 2. Build & Train a model
# 3. Evaluation
# 4. Prediction

# ---------------------

# 1 - Data preparation:

data = pd.read_csv("COURSE/EXERCICE/CSV/03_icecream_sales.csv")

print(data.head()) # Afficher les 5 premières lignes du DataFrame pour avoir un aperçu des données.
print(data.info()) # Afficher des informations sur le DataFrame, y compris le nombre de lignes, le nombre de colonnes, les types de données et le nombre de valeurs non nulles dans chaque colonne.
print(data.count()) # Afficher le nombre de valeurs non nulles dans chaque colonne du DataFrame.

# 2.1 - Build the model:

x = data[['Temperature']] # Sélectionner la colonne 'Temperature' comme variable indépendante (X) et la mettre dans un DataFrame.
y = data['Sales'] # Sélectionner la colonne 'Sales' comme variable dépendante (y) et la mettre dans une Series.

## 2.2 - Train the model:

from sklearn.linear_model import LinearRegression

regressor = LinearRegression()
regressor.fit(x, y)

## 3 - Evaluate the model:

slope = regressor.coef_
intercept = regressor.intercept_
r_squared = regressor.score(x, y)
y_prediction = regressor.predict(x)

print("....")
print(slope)
print(intercept)
print(r_squared)
print(y_prediction)
print("....")

# Interprtation:

# a = slope = 5.96 > 0. So when X (Temperature) increases by 1 unit, Y (Sales) also increases by 5.96 units.
# b = intercept = b = 35.56 => When X (Temperature) is 0, Y (Sales) is 35.56 units.
# r² = r_squared = 0.925 => The temperature explains 92.5% of the variation in ice cream sales. The model fits the data well.

# y = ax + b => y = 5.96x + 35.56

## 4 - Prediction of the model:

# We use the previous regressor variable. But it will create a warning.

x_new = pd.DataFrame([[10], [30], [40]], columns=x.columns)
y_new = regressor.predict(x_new)

print(y_new) # => Each new point in x_new is used to predict the corresponding value in y_new using the trained linear regression model.

# Exemple : (X) => regressor.predict donne le (Y) correspondant.

# Température de 10°C => Ventes de 95.16 unités, 
# Température de 30°C => Ventes de 214.36 unités, 
# Température de 40°C => Ventes de 274.96 unités.

# r2 = 0.93 ~ proche de 1 donc le modèle est bon pour prédire les ventes de glaces en fonction de la température.

############
# Chapter 4.2.2: Multiple linear regression:
############

# A Multiple linear regression is a statistical method used to model the relationship between two or more independent
# variable 𝑥1,𝑥2,𝑥3,...𝑥𝑛 and a dependent variable 𝑦.
# The model is expressed by the relation:

# 1 - Data preparation:

data = pd.read_csv("COURSE/EXERCICE/CSV/10_USA_Housing.csv")

print(data.head())
print(data.info())
print(data.count())

data = data.dropna() # Remove rows with missing values in the DataFrame. inplace=True modifies the original DataFrame.
numeric_df = data.select_dtypes(include=['number']) # Select only numeric columns from the DataFrame.

print(numeric_df.head())

# 2.1 - Build & Train the model:

y = numeric_df['Price'] # Sélectionner la colonne 'Price' comme variable dépendante (y) et la mettre dans une Series.

all_x = numeric_df.drop('Price', axis=1) # Supprimer le y de all_x pour garder que les variables indépendantes.

print(all_x.head())

regressor2 = LinearRegression()
regressor2.fit(all_x, y)

# 3 - Evaluate the model:

coefficients = regressor2.coef_
intercept = regressor2.intercept_
r_squared = regressor2.score(all_x, y)
y_prediction = regressor2.predict(all_x)
coefficients_df = pd.DataFrame(regressor2.coef_, all_x.columns, columns=['Coefficient']) # Chaque coefficient dépend de l'unité de sa variable. Leur taille ne peut pas être comparé.

print("....")
print(coefficients)
print(intercept)
print(r_squared)    # => The 5 variables explains 91.8% of the variation in house prices. The model fits the data well.
print(y_prediction)
print(coefficients_df)
print("....")

# 4. Prediction of the model:

new_x = pd.DataFrame([[7950, 3, 2, 1, 50000]], columns=all_x.columns)
new_y = regressor2.predict(new_x)

print(new_y) # => Give the predicted price, can be trusted because r² = 0.918 ~ close to 1.

# We trust above r2 ~ 0.65

############
# Chapter 4.3: Train & Split the dataset into training and testing sets:
############

print("jjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjj")

data = pd.read_csv("COURSE/EXERCICE/CSV/09_Salary_Data.csv")

data = data.dropna() # Remove rows with missing values (6 rows here), otherwise LinearRegression crashes with "Input X contains NaN".

data.head()
data.info()
data.count()

x_data = data[['Years of Experience']]
y_data = data['Salary']

from sklearn.model_selection import train_test_split

# We first split the dataset into training and testing sets:

# 1) The training set is used to train the model.
# 2) The testing set is used to evaluate the model's performance on unseen data. 

# We use a test size of 1/3, meaning that 33% of the data will be used for testing and 67% for training. 

x_train, x_test, y_train, y_test = train_test_split(x_data, y_data, test_size=1/3, random_state=0)

regressor = LinearRegression()

regressor.fit(x_train, y_train) # Train the model using the training set.

r_squared = regressor.score(x_train, y_train) # Evaluate the model's performance on the training set.

print(regressor.coef_)
print(regressor.intercept_)
print(r_squared)

y_test_predict = regressor.predict(x_test) # Predict the target variable for the testing set.
r_squared_test = regressor.score(x_test, y_test) # Evaluate the model's performance on the testing set.

print(r_squared_test)

x_prediction = pd.DataFrame([[30],  [40]], columns=x_data.columns)
y_prediction = regressor.predict(x_prediction)

print(y_prediction) # => Each new point in x_prediction is used to predict the corresponding value in y_prediction using the trained linear regression model.

# We compare the r² of the training set and the testing set to see if the model is overfitting or underfitting.

############
# Chapter 4.4: Logistic Regression:
############

# Logistic Regression → a statistical and machine learning method for classification problems.

# Used to predict a categorical dependent variable (e.g., yes/no, true/false).

# Main purpose: estimate the probability that an event will occur.

# Output: a probability between 0 and 1.
    # • 0 = negative class (No spam / Legitime transaction)
    # • 1 = positive class (Spam / Fraudulent transaction)

# Threshold <===> A cutoff point chosen to classify the output (default = 0.5)
    # • if probability > 0.5 → classify as positive class (1)
    # • if probability <= 0.5 → classify as negative class (0)

print("^^^^^^^^^^")

import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.inspection import DecisionBoundaryDisplay

# 1. Data preparation:

x_data_2 = np.array([[0, 0], [0, 1], [1, 1], [1, 0], [2, 3], [3, 2], [3, 3], [2, 2], [4, 4], [3, 4]])
y_data_2 = [0, 0, 0, 0, 1, 1, 1, 1, 1, 0]

# 2. Build & Train the model:

model = LogisticRegression()
model.fit(x_data_2, y_data_2)


# 2.2 - Build & Train the model - visualization:

disp = DecisionBoundaryDisplay.from_estimator(model, x_data_2, response_method="predict", alpha=0.5)
disp.ax_.scatter(x_data_2[:, 0], x_data_2[:,1], c=y_data_2, edgecolor="k")

plt.show()

# Interpretation:

# Purple area => The model predicts 0.
# Yellow area => The model predicts 1.

# 3 - Evaluation:

from sklearn import metrics

y_predict = model.predict(x_data_2) # Predict the target variable for the testing set.

print(y_predict)

confusion_matrix = metrics.confusion_matrix(y_data_2, y_predict) # Compute the confusion matrix to evaluate the accuracy of the classification model.

cm_display = metrics.ConfusionMatrixDisplay(confusion_matrix=confusion_matrix) # Create a confusion matrix display object.
cm_display.plot() # Plot the confusion matrix.

plt.show()

report = metrics.classification_report(y_data_2, y_predict) # Generate a classification report that includes precision, recall, f1-score, and support for each class.

print(report)

# Interpretation confusion matrix (comment la lire):

# Lignes = vraie classe (True label, à gauche)
# Colonnes = classe prédite (Predicted label, en bas)

# +------------+-------------------------------------+-------------------------------------+
# |            | Prédit 0                            | Prédit 1                            |
# +------------+-------------------------------------+-------------------------------------+
# | Vraiment 0 | 4 : vrais négatifs, bonnes réponses | 1 : faux positif, erreur            |
# +------------+-------------------------------------+-------------------------------------+
# | Vraiment 1 | 0 : faux négatif, erreur            | 5 : vrais positifs, bonnes réponses |
# +------------+-------------------------------------+-------------------------------------+

# La diagonale (4 et 5) compte les bonnes réponses. Plus elle est grande, mieux c'est.

# Hors de la diagonale (1 et 0), ce sont les erreurs :
    # • 1 : un point qui vaut vraiment 0 a été prédit 1. C'est le point (3, 4) : il est entouré de points de classe 1,
    #       donc le modèle lui donne une probabilité de 0.81 d'être un 1.
    # • 0 : aucun vrai 1 n'a été prédit 0.

# Total = 4 + 1 + 0 + 5 = 10, soit le nombre de points de y_data_2.

# Les couleurs ne donnent aucune information de plus. Elles reprennent juste le nombre (barre à droite : jaune = beaucoup, violet = peu).

# Interpretation classification report:

# Sortie de print(report) :

#               precision    recall  f1-score   support
#
#            0       1.00      0.80      0.89         5
#            1       0.83      1.00      0.91         5
#
#     accuracy                           0.90        10
#    macro avg       0.92      0.90      0.90        10
# weighted avg       0.92      0.90      0.90        10

# C'est quoi "classe 0" et "classe 1" ?
    # Une classe = une valeur possible de y. Ici y_data_2 ne contient que des 0 et des 1, donc il y a 2 classes.
    #       - classe 0 = les points dont la vraie réponse est 0 (classe négative, ex : "pas spam").
    #             Ici 5 points : [0, 0], [0, 1], [1, 1], [1, 0], [3, 4].
    #       - classe 1 = les points dont la vraie réponse est 1 (classe positive, ex : "spam").
    #             Ici 5 points : [2, 3], [3, 2], [3, 3], [2, 2], [4, 4].
    # Dans le report, la ligne "0" donne les scores pour la classe 0, la ligne "1" pour la classe 1.
    # Dans le projet, y vaut 'no' ou 'yes' : les lignes s'appellent directement "no" (comme la classe 0) et "yes" (comme la classe 1).

# Les valeurs à regarder (de 0 à 1, plus c'est proche de 1, mieux c'est) :

    # 1. accuracy = 0.90 : le modèle a raison pour 9 points sur 10. C'est la note globale.

    # 2. precision et recall de chaque classe : ils disent QUEL type d'erreur le modèle fait.
    #       - precision = quand le modèle prédit cette classe, il a raison combien de fois ?
    #             Classe 1 : 0.83 => il prédit 6 fois "1", dont 5 justes.
    #       - recall = sur les vrais points de cette classe, combien le modèle en retrouve ?
    #             Classe 0 : 0.80 => il retrouve 4 vrais 0 sur 5 (il rate le point (3, 4)).

    # 3. support = nombre de vrais points par classe (5 et 5). Il montre si une classe est rare.
    #       Si une classe est rare, l'accuracy peut être bonne alors que le modèle rate cette classe.

# À ignorer : macro avg et weighted avg (le cours ne les commente pas). f1-score = precision et recall réunis en une note, secondaire.

# Exemple du projet (Task 6, sur le test) : accuracy = 0.88, mais recall 'yes' = 0.17.

# Le modèle ne retrouve que 32 souscripteurs sur 186. Comme les 'yes' sont rares (186 sur 1507), l'accuracy cache ce problème.
# Pour la banque, la valeur importante est le recall de 'yes'.

# -----------------------------

# 4 - Prediction of the model:

X_test = [[3.5, 3]]

y_test_predict = model.predict_proba(X_test) # Predict the target variable for the testing set.
y_test = model.predict(X_test) # Predict the target variable for the testing set.

print(y_test) # => Each new point in X_test is used to predict the corresponding class in y_test using the trained logistic regression model.
print(y_test_predict) # => Each new point in X_test is used to predict the corresponding probability in y_test_predict using the trained logistic regression model.

# y_test => sum() => [[0.16, 0.84]]         (Somme = 1)
# y_test_predict => [1]

# The point (3.5, 3) has 16% probability of being class 0 & 84% probability of being class 1. 
# The model predicts class 1 because the probability is greater than 0.5.

# ------------------------------

# File insurance_data.csv: 27 people, their age and whether they bought life insurance (bought_insurance: 1 = yes, 0 = no).
# Question: can we predict whether a person buys life insurance from their age?

# 5.1 - Data preparation (slide 15):

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn import metrics
from sklearn.metrics import classification_report

df = pd.read_csv("COURSE/EXERCICE/CSV/08_insurance_data.csv") # Load the data (on the slide: "CSV/insurance_data.csv").
print(df.head()) # Display the first 5 rows.

#    age  bought_insurance
# 0   22                 0
# 1   25                 0
# 2   47                 1
# 3   52                 0
# 4   46                 1

# Interpretation:
    # • df.head() shows the first 5 people: their age and whether they bought life insurance (1 = yes, 0 = no).

# 5.2 - Build & Train the model (slide 15):

X = df[["age"]]              # 2D: a table with one column (double brackets), as scikit-learn expects.
y = df["bought_insurance"]   # The 0/1 target.

model = LogisticRegression() # Build the model.
model.fit(X, y)              # Train the model on the 27 people.

# Interpretation:
    # • X = df[["age"]] keeps age as a table (2D), as scikit-learn expects; y is the 0/1 target.
    # • model.fit(X, y) trains the logistic regression on the 27 people.

# 5.3 - Evaluation (slides 16 and 17):

# i - Compute y_predict:

y_predict = model.predict(X) # Predicted class for each of the 27 people.

print(y_predict)

# [0 0 1 1 1 1 1 1 1 1 0 0 0 0 1 1 0 1 0 0 0 0 1 1 1 1 0]

# ii - Confusion matrix:

confusion_matrix = metrics.confusion_matrix(y, y_predict) # True values first, predictions second.
cm_display = metrics.ConfusionMatrixDisplay(confusion_matrix=confusion_matrix) # Create the display object.
cm_display.plot() # Plot the confusion matrix.

plt.show()

# +----------+--------------+--------------+
# |          | Predicted 0  | Predicted 1  |
# +----------+--------------+--------------+
# | Actual 0 | 11 (correct) | 2 (errors)   |
# +----------+--------------+--------------+
# | Actual 1 | 1 (error)    | 13 (correct) |
# +----------+--------------+--------------+

# Interpretation – confusion matrix:
    # • y_predict: the predicted class for each of the 27 people (0 = will not buy, 1 = will buy).
    # • 11: people who did not buy were predicted "no" → correct.
    # • 13: buyers were predicted "yes" → correct.
    # • 2: people who did not buy were predicted "yes" → errors.
    # • 1: one buyer was predicted "no" → error.
    # → 24 correct predictions out of 27, 3 errors.

# iii - Classification report:

print(classification_report(y, y_predict))

#               precision    recall  f1-score   support
#
#            0       0.92      0.85      0.88        13
#            1       0.87      0.93      0.90        14
#
#     accuracy                           0.89        27
#    macro avg       0.89      0.89      0.89        27
# weighted avg       0.89      0.89      0.89        27

# Interpretation – classification report:
    # • Accuracy = 0.89: the model is right for 24 people out of 27.
    # • Class 1 (buyers) – precision = 0.87: when it predicts "buys", it is right 87% of the time (13 of 15);
    #   recall = 0.93: it finds 13 of the 14 real buyers. F1-score = 0.90: it combines precision and recall
    #   into one score, and both are high for buyers.
    # • Class 0 (non-buyers) – precision = 0.92: when it predicts "does not buy", it is right 92% of the time (11 of 12);
    #   recall = 0.85: it finds 11 of the 13 non-buyers. F1-score = 0.88: it combines precision and recall
    #   into one score, and it is a bit lower because the model misses 2 non-buyers.
    # → Age predicts the purchase well.

# 5.4 - Prediction (slide 18):

X_test = pd.DataFrame([[35]], columns=X.columns) # A new person aged 35, with the same column name as X ("age").

print(model.predict_proba(X_test)) # Probability of class 0 and of class 1.
print(model.predict(X_test))       # Predicted class (threshold = 0.5).

# [[0.62749871 0.37250129]]
# [0]

# Interpretation:
    # • predict_proba → [0.63, 0.37]: a 35-year-old person has a 63% probability of not buying insurance
    #   and a 37% probability of buying it.
    # • predict → [0]: 0.37 < 0.5 (threshold), so the model predicts that this person will not buy life insurance.
    
##########################
# Chapter 5: Modeling: PCA & Segmentation:
##########################

############
# Chapter 5.1: PCA & Segmentation:
############

# Supervised learning => il y a un y à prédire (chapitre 4).
    # • Regression => prédire un nombre (LinearRegression).
    # • Classification => prédire une catégorie (LogisticRegression).

# Unsupervised learning => pas de y, on cherche une structure dans les données.
    # • PCA => résumer beaucoup de variables en quelques-unes.
    # • K-means => regrouper les clients qui se ressemblent (segments).

# PCA => remplace des variables corrélées par quelques "principal components" (PC1, PC2...),
#        en gardant le plus d'information possible (la variance).

# À utiliser quand il y a trop de variables, qu'elles sont corrélées, ou pour tracer les données en 2D.

# Marketing : 100 variables clients => quelques components, ex "sensibilité au prix", "fidélité à la marque".

# -----------

# The 4 steps of PCA:

# 1. Data Preparation
# 2. Standardize Features
# 3. Apply PCA
# 4. Analyze Results

# 1. Data Preparation:

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

df = pd.read_csv("COURSE/EXERCICE/CSV/07_marketing_campaign.csv")

df.info()
df = df.dropna() # Remove rows with missing values (inplace=True modifies the original DataFrame).

numeric_df = df.select_dtypes(include=['number']) # Select only numeric columns from the DataFrame.
numeric_df = numeric_df.drop(columns=['unnamed: 0', 'id', 'z_costcontact', 'z_revenue','acceptedcmp1', 'acceptedcmp2', 'acceptedcmp3','acceptedcmp4', 'acceptedcmp5', 'complain', 'response'])
numeric_df.shape # (2216, 16)

# 2. Standardize Features:

scaler = StandardScaler()
scaled_data = scaler.fit_transform(numeric_df) # Standardize the numeric features to have a mean of 0 and a standard deviation of 1.

# pca = PCA() => garde TOUS les components (ici 16, un par variable), aucune réduction.
#                Quand : on ne sait pas encore combien en garder. On regarde le tableau, puis on choisit avec la règle de Kaiser (eigenvalue > 1).
# pca = PCA(0.95) => garde le plus petit nombre de components qui expliquent au moins 95 % de la variance. Python choisit le nombre.
#                Quand : on veut garder un niveau d'information fixé (ex des visages : ~150 components pour 95 %). Même chose que PCA(n_components=0.95).
# pca = PCA(n_components=2) => garde exactement 2 components, quelle que soit la variance gardée.
#                Quand : on veut tracer les données sur un graphique en 2D (PC1, PC2).

pca = PCA()
new_data = pca.fit_transform(scaled_data) # Apply PCA to the standardized data and transform it into principal components.

explained_var_r = pca.explained_variance_ratio_

cumulative_var = np.cumsum(explained_var_r)

results = pd.DataFrame(
    {
        'eigenvalue': pca.explained_variance_,
        'explained %': explained_var_r * 100,
        'cumulative %': cumulative_var * 100
    }, index=[f'PC{i+1}' for i in range(len(explained_var_r))]
)

results.round(2)

# ! To know how many components to keep, we use the Kaiser rule:

# Kaiser rule: PC1 = 6.09, PC2 = 1.95, PC3 = 1.23 and PC4 = 1.01 are greater than 1; PC5 = 0.83 is smaller than 1 → we keep 4 components
# % of information kept: the cumulative % of PC4 is 64.21% → the 4 components keep about 64% of the information,  with 4 columns instead of 16.

# Add: 10_KaiserRule.png

# On prend que les PC dont l'eigenvalue > 1 (règle de Kaiser) => ici PC1, PC2, PC3 et PC4.
# PC5 non inclut car son eigenvalue = 0.83 < 1. On garde donc 4 components, qui gardent ~64% de l'information. (Voir cumulative).

# Elbow: Visuel où la courbe s'aplatit. On prend le nombre de components avant que la courbe ne s'aplatisse.

############
# Chapter 5.2: Segmentation (Clustering):
############

# Segmentation is the act of dividing a population into distinct groups based on predetermined criteria.
# Clustering is a powerful unsupervised machine learning technique used for customer segmentation.
# It  helps you  find natural  groupings within  your data  without needing  to define  those groups beforehand.

# The 4 steps of clustering:

# 1. Prepare the data.
# 2. Scaling the Features.
# 3. Clustering & Segmentation.
# 4. Visualisation.

print("ooooooooooooooooooooooooo")

import os

os.environ['OMP_NUM_THREADS'] = '1'

from sklearn.cluster import KMeans
from sklearn.preprocessing import MinMaxScaler

df = pd.read_csv("COURSE/EXERCICE/CSV/12_income.csv")

print(df.count())
print(df.head())

numeric_df = df.select_dtypes(include=['number']) # Select only numeric columns from the DataFrame.

scaler = MinMaxScaler()
scaled_data = scaler.fit_transform(numeric_df) # Scale the numeric features to a range between 0 and 1.

# Déterminer K: The optimal number of clusters (K) is determined using the Elbow method, which involves plotting the sum of squared distances (SSE) for different values of K and identifying the "elbow" point where the rate of decrease in SSE slows down.

sse = []

k_rng = range(1, 10) # Test K values from 1 to 10.

for k in k_rng:

    km = KMeans(n_clusters=k, n_init=10, random_state=0) # Create a KMeans instance with k clusters.
    km.fit(scaled_data) 
    sse.append(km.inertia_) # Append the sum of squared distances of samples to their closest cluster center (inertia) to the list.


km = KMeans(n_clusters=3, n_init=10, random_state=0) # Create a KMeans instance with 3 clusters (chosen based on the Elbow method).
y_predicted = km.fit_predict(scaled_data) # Fit the KMeans model to the scaled data and predict the cluster labels for each sample.

print(y_predicted) # Print the predicted cluster labels for each sample in the dataset.

numeric_df['cluster'] = y_predicted # Add the predicted cluster labels as a new column in the numeric DataFrame.

print(numeric_df.head()) # Print the first 5 rows of the numeric DataFrame, which now includes the cluster labels.

g = plt.figure()

sns.scatterplot(data=numeric_df, x='Age', y='Income($)', hue='cluster', palette='viridis')

centroids = km.cluster_centers_

centroids_original_scale = scaler.inverse_transform(centroids) # Transform the centroids back to the original scale of the data.

plt.scatter(
    centroids_original_scale[:, 0], 
    centroids_original_scale[:, 1],
    s=30,  # size of the centroid markers
    c='red',  # color of the centroid markers
    marker='*',  # marker shape for the centroids
    label='Centroids',
    edgecolor='r'
)

plt.title("Income per Age - Scaled ")
plt.ylabel(" Income ")
plt.xlabel(" Age ")
plt.legend()

plt.show()

numeric_df.groupby('cluster').mean().round(1) # Calculate the mean values of each feature for each cluster to understand the characteristics of each segment.
numeric_df.groupby('cluster').value_counts().sort_index() # Count the number of samples in each cluster to understand the distribution of the data across the segments.

# ---------------------------------------------------------

# Add: 11_which_model.png