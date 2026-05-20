# Used Cars Price Prediction and Analysis Using Machine Learning
## Project Overview
This Final Year Project (FYP) aims to predict used car prices by leveraging machine learning techniques, combined with statistical validation, feature selection, hyperparameter optimization, and explainable artificial intelligence (XAI).

This project aims to investigate how different data preprocessing techniques, feature selection methods, and machine learning algorithms affect prediction accuracy and model interpretability.

The overall objective is to develop a reliable machine learning framework capable of accurately estimating used car prices based on vehicle specifications, performance characteristics, and market-related attributes.

## Problem Statement 1: Missing Value Imputation
Real-world used car datasets often contain missing or incomplete information. These issues can negatively impact data quality, reduce prediction accuracy, and undermine the reliability of machine learning models.

### Objective
To identify the most appropriate method for imputing missing values to maintain data quality and improve the accuracy of machine learning predictions.

### Imputation Methods Evaluated
1. Numerical Imputation
    - Mean Imputation
    - KNN Imputation

2. Categorical Imputation
    - Mode Imputation
    - MICE Impuatation
  
### Statistical Validation
The following methods were used to statistically validate the interpolation methods:
1. Numerical Feature Validation
   - Kolmogorov-Smirnov Test (KS Test)
   - Wasserstein Distance
  
2. Categorical Feature Validation
   - Chi-Square Goodness of Fit Test
   - Cramér's V

### Final Imputation Combinations
1. Mean + Mode
2. Mean + MICE
3. KNN + Mode
4. KNN + MICE

### Key Findings
By more effectively preserving the original data distribution, KNN + MICE achieves optimal overall statistical validation performance

## Problem Statement 2: Feature Selection
Used car datasets contain a large number of vehicle attributes, and irrelevant or redundant features may introduce noise, increase model complexity, reduce computational efficiency, and lead to overfitting, ultimately affecting the performance and generalization ability of machine learning models.

### Objective
To identify the most important factors affecting used car prices while filtering out irrelevant information.

### Feature Selection Methods
The following feature selection techniques were evaluated:

1. Boruta Feature Selection
2. Recursive Feature Elimination (RFE)
3. Common Features
   - Features selected by both Boruta and RFE
4. Mixed Features
   - Combination of selected features from both methods.


