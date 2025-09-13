# Iris Flower ANOVA Analysis
The objective of this project is to analyze the Iris flower dataset and determine whether the mean Sepal Width differs significantly among the three species—Setosa, Versicolor, and Virginica—using One-Way ANOVA statistical testing.

## Tools & Technologies
- Programming Language: Python
- Libraries: Pandas, NumPy, Matplotlib, Seaborn, SciPy

## Dataset Used
- <a href="https://github.com/rohan-784/Anova_Testing/commit/fbfa0d3c59ba2d35ddbce1a8d13f6ad630fa37c7">Iris Dataset</a>

## Problem Statement
Determine whether the mean Sepal Width of the three Iris species (Setosa, Versicolor, Virginica) are equal or significantly different using One-Way ANOVA.
The null hypothesis (H₀) assumes no difference in mean Sepal Width across species, while the alternative hypothesis (H₁) states that at least one species has a different mean.

## Process
1. Data Loading & Exploration
- Imported dataset using Pandas and performed initial exploration (df.info(), df.describe()).
2. Data Preprocessing
- Encoded categorical target values into numeric form (0, 1, 2) using Label Encoding for analysis.
3. Grouping & Segmentation
- Grouped data by species to extract Sepal Width for each species.
4. Data Visualization
- Used Matplotlib and Seaborn to create KDE plots, histograms, and scatter plots to visualize feature distributions.
5. Statistical Analysis
- Conducted One-Way ANOVA (scipy.stats.f_oneway) to test the null hypothesis that mean Sepal Width is equal across all three species.
6. Hypothesis Testing
- Significance level (α) set at 0.05.

## Project Insights
1. The mean Sepal Width varies across species:
- Setosa: Highest average Sepal Width
- Versicolor & Virginica: Lower and closer mean values
2. ANOVA test returned a p-value ≈ 0, indicating strong evidence to reject the null hypothesis.
3. Visualizations confirmed clear separation in Sepal Width distribution between Setosa and the other species.

## Final Conclusion
The One-Way ANOVA test concludes that at least one species has a significantly different mean Sepal Width compared to the others.
This statistical evidence supports the biological classification of Iris flowers and demonstrates how hypothesis testing can validate natural species differences.
