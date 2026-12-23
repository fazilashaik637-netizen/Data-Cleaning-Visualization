
# ==========================================
# DATA CLEANING AND VISUALIZATION PROJECT
# ==========================================

# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load the dataset
df = pd.read_csv("data/StudentsPerformance.csv")

print("\n========== ORIGINAL DATASET ==========")
print(df.head())

# Step 2: Check dataset information
print("\n========== DATASET INFORMATION ==========")
print(df.info())

# Step 3: Check missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Step 4: Check duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print("Duplicates:", df.duplicated().sum())

# Step 5: Remove duplicate records
df = df.drop_duplicates()

# Step 6: Handle missing values
for column in df.select_dtypes(include="number").columns:
    df[column] = df[column].fillna(df[column].median())

for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].fillna(df[column].mode()[0])

# Step 7: Check cleaned dataset
print("\n========== CLEANED DATASET ==========")
print(df.head())

print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Step 8: Save cleaned dataset
df.to_csv("output/cleaned_students_performance.csv", index=False)

print("\nCleaned dataset saved successfully!")

# Step 9: Generate statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe())

# Step 10: Visualize score distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["math score"], kde=True)
plt.title("Distribution of Mathematics Scores")
plt.xlabel("Math Score")
plt.ylabel("Number of Students")
plt.savefig("visualizations/math_score_distribution.png")
plt.close()

print("\nData cleaning and visualization completed!")

# ==========================================
# ADDITIONAL DATA VISUALIZATIONS
# ==========================================

# 1. Comparison of average subject scores
plt.figure(figsize=(8, 5))

average_scores = df[
    ["math score", "reading score", "writing score"]
].mean()

average_scores.plot(kind="bar")

plt.title("Average Scores in Different Subjects")
plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("visualizations/average_subject_scores.png")
plt.close()


# 2. Average scores by gender
plt.figure(figsize=(9, 5))

gender_scores = df.groupby("gender")[
    ["math score", "reading score", "writing score"]
].mean()

gender_scores.plot(kind="bar")

plt.title("Average Scores by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Score")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("visualizations/gender_score_comparison.png")
plt.close()


# 3. Score distribution by lunch type
plt.figure(figsize=(8, 5))

sns.boxplot(data=df, x="lunch", y="math score")

plt.title("Math Scores by Lunch Type")
plt.xlabel("Lunch Type")
plt.ylabel("Math Score")
plt.tight_layout()
plt.savefig("visualizations/lunch_score_comparison.png")
plt.close()


# 4. Correlation heatmap
plt.figure(figsize=(8, 5))

correlation = df[
    ["math score", "reading score", "writing score"]
].corr()

sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")

plt.title("Correlation Between Student Scores")
plt.tight_layout()
plt.savefig("visualizations/correlation_heatmap.png")
plt.close()


print("\nAll additional visualizations created successfully!")
