# Import libraries
import pandas as pd

# -------------------------------
# Task 1: Load and Explore Dataset
# -------------------------------

try:
    # Load the CSV dataset
    df = pd.read_csv('iris.csv')
    print("Dataset loaded successfully!\n")
except FileNotFoundError:
    print("❌ Error: File not found. Please check the file path.")

# Display first 5 rows
print("First 5 rows:")
print(df.head())

# Explore dataset structure
print("\nDataset info:")
print(df.info())

# Summary statistics
print("\nSummary statistics:")
print(df.describe())

# Check for missing values
print("\nMissing values per column:")
print(df.isnull().sum())

# Clean dataset by dropping missing values
df_cleaned = df.dropna()
print("\nDataset after handling missing values:")
print(df_cleaned.info())
# -------------------------------
# Task 2: Basic Data Analysis
# -------------------------------

# Compute basic statistics
print("\nBasic statistics of numerical columns:")
print(df_cleaned.describe())

# Group by species and calculate mean
grouped = df_cleaned.groupby('species').mean()
print("\nMean of numerical columns per species:")
print(grouped)

# Observations
print("\nObservations:")
print("✔ Species 0,1,2 have different average sepal and petal sizes.")
print("✔ Petal length shows the largest variation across species.")
# Import visualization libraries
import matplotlib.pyplot as plt
import seaborn as sns

# Set Seaborn style
sns.set(style="whitegrid")

# -------------------------------
# Task 3: Data Visualization
# -------------------------------

# 1️⃣ Line Chart: Sepal length
plt.figure(figsize=(8,5))
plt.plot(df_cleaned.index, df_cleaned['sepal length (cm)'], marker='o')
plt.title('Line Chart of Sepal Length')
plt.xlabel('Index')
plt.ylabel('Sepal Length (cm)')
plt.show()

# 2️⃣ Bar Chart: Average petal length per species
plt.figure(figsize=(8,5))
sns.barplot(x='species', y='petal length (cm)', data=df_cleaned)
plt.title('Average Petal Length per Species')
plt.xlabel('Species')
plt.ylabel('Petal Length (cm)')
plt.show()

# 3️⃣ Histogram: Distribution of sepal width
plt.figure(figsize=(8,5))
plt.hist(df_cleaned['sepal width (cm)'], bins=10, color='skyblue', edgecolor='black')
plt.title('Distribution of Sepal Width')
plt.xlabel('Sepal Width (cm)')
plt.ylabel('Frequency')
plt.show()

# 4️⃣ Scatter Plot: Sepal length vs Petal length
plt.figure(figsize=(8,5))
plt.scatter(df_cleaned['sepal length (cm)'], df_cleaned['petal length (cm)'], color='green')
plt.title('Sepal Length vs Petal Length')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Petal Length (cm)')
plt.show()
