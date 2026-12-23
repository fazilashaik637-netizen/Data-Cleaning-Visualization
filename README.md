# Data Cleaning and Visualization Project

## 1. Project Overview

This project focuses on cleaning, processing, and visualizing the Students Performance in Exams dataset using Python. The main objective is to prepare accurate and organized data and understand student performance through different visualizations.

## 2. Dataset Description

The dataset contains information about 1,000 students, including:

- Gender
- Race/Ethnicity
- Parental Level of Education
- Lunch
- Test Preparation Course
- Math Score
- Reading Score
- Writing Score

## 3. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Visual Studio Code

## 4. Data Cleaning Process

The following data-cleaning operations were performed:

- Loaded the original CSV dataset using Pandas.
- Checked for missing values.
- Checked and removed duplicate records.
- Filled missing numerical values using the median.
- Filled missing categorical values using the mode.
- Generated a summary of the cleaned dataset.
- Exported the cleaned dataset as a CSV file.

## 5. Data Visualization

Five visualizations were created:

1. Math Score Distribution
2. Average Subject Scores
3. Gender Score Comparison
4. Lunch Score Comparison
5. Correlation Heatmap

These visualizations help understand student performance and relationships between different variables.

## 6. Project Structure

```text
Data-Cleaning-Visualization/
│
├── data/
│   └── StudentsPerformance.csv
│
├── output/
│   └── cleaned_students_performance.csv
│
├── visualizations/
│   ├── math_score_distribution.png
│   ├── average_subject_scores.png
│   ├── gender_score_comparison.png
│   ├── lunch_score_comparison.png
│   └── correlation_heatmap.png
│
├── data_cleaning.py
└── README.md
```

## 7. How to Run the Project

1. Install Python on your system.
2. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

3. Run the Python program:

```bash
python data_cleaning.py
```

4. The cleaned dataset will be saved in the output folder, and visualizations will be saved in the visualizations folder.

## 8. Conclusion

This project helped in understanding the importance of data cleaning and visualization. Python libraries were used to process the dataset, handle missing values and duplicates, and create meaningful graphs to analyze student performance.