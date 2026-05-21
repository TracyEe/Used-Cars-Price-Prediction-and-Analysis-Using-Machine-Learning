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

### Key Findings from Problem Statement 1 
The results showed that:
- KNN-based numerical imputation achieved better numerical distribution preservation compared to mean imputation.
- MICE-based categorical imputation achieved better categorical distribution preservation compared to mode imputation.
- The KNN + MICE combination achieved the best overall statistical ranking.
- The KNN + Mode combination also demonstrated strong machine learning prediction performance.

Therefore, the following datasets were selected for further analysis in PS2:
- _Completed_Impute_with_KNN_MICE.csv_
- _Completed_Impute_with_KNN_Mode.csv_

Compared to other interpolation combinations, these datasets performed best in statistical validation and demonstrated stronger predictive power. These datasets are used in PS2 for feature selection, hyperparameter tuning, SHAP analysis, and model performance comparison.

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

### Hyperparameter Optimization Methods
1. Grid Search
2. Random Search
3. Bayesian Search Optimization

###  Machine Learning Models
2. XGBoost Regressor
3. LightGBM Regressor
4. Gradient Boosting Regressor

### Key Findings from Problem Statement 2
| Dataset | Feature Selection | Hyperparameter Optimization | Best Model | R² Score | RMSE | MAE | MAPE |
|---|---|---|---|---|---|---|---|
| Completed_Impute_with_KNN_MICE.csv | RFE (37 Features) | Bayesian Search | LightGBM | 0.9487 | 80120.3225 | 51725.0490 | 10.7225 |
| Completed_Impute_with_KNN_Mode.csv | Boruta (37 Features) | Bayesian Search | Random Forest | 0.9157 | 310353.5745 | 91076.2320 | 12.6422 |

The KNN + MICE dataset achieved significantly stronger prediction performance compared to the KNN + Mode dataset, demonstrating better model generalization capability and lower prediction error.

### SHAP Key Findings
#### Most Important Features
<img width="3495" height="1343" alt="shap_beeswarm_rfe_top37_KNN_MICE_features_new" src="https://github.com/user-attachments/assets/7fbe322a-371b-43a2-92a2-65f9720dc59c" />
SHAP analysis identified the following features as the leading predictors:
1. Manufacturing Year (myear)
2. Max Power Delivered
3. Mileage (km)
4. Alloy Wheel Size
5. Width
6. Wheel Base
7. Top Speed
8. Acceleration
   
### Best and Worst Prediction Analysis
#### Best Prediction Waterfall Plot
<img width="3676" height="1653" alt="shap_waterfall_best_prediction_rfe_top37_KNN_MICEnew" src="https://github.com/user-attachments/assets/aa122f56-0e2b-465a-829d-ed14bdb34b48" />
The best-performing prediction instance achieved an extremely low prediction error, which fully demonstrates the model's strong generalization ability.

Key observations include:
- Manufacturing year (myear) positively contributed toward vehicle price prediction.
- Lower mileage (km) supported higher resale value.
- Balanced engine performance and vehicle dimensions produced realistic market pricing behavior.
- The model handled common vehicle configurations effectively.

#### Worst Prediction Waterfall Plot
<img width="4143" height="1653" alt="shap_waterfall_worst_prediction_rfe_top37_KNN_MICEnew" src="https://github.com/user-attachments/assets/3ae7dc74-1dc4-423e-aee0-21ceeb087b76" />
The instance with the poorest prediction performance exhibited a very large prediction error, as several performance-related features had a significant impact on the predicted price.

Key observations include:
- Max Power Delivered and Max Torque Delivered contributed excessively toward predicted prices.
- Performance-related attributes such as acceleration and top speed strongly increased model output.
- Rare vehicle configurations and luxury vehicle characteristics produced unstable predictions.

These findings suggest that it remains difficult to accurately model the pricing of high-performance or luxury vehicles, as the datasets may not fully capture certain real-world pricing factors, such as brand perception, market demand, and vehicle condition.

## Problem Statement 3: Hyperparameter Optimization and Model Performance Comparison
### Objective
To identify the most effective hyperparameter optimization methods to improve the performance of machine learning models.

### Hyperparameter Optimization Methods
1. Grid Search
2. Random Search
3. Bayesian Search Optimization

Compared to grid search and random search, **Bayesian search optimization** consistently achieves better model performance by identifying optimal parameter combinations at a lower computational cost.

### Final Model Performance Comparison
| Model | R² Score | Adjusted R² | MAE | RMSE | MAPE |
|---|---|---|---|---|---|
| Random Forest | 0.9153 | 0.9148 | 91033.85 | 311203.22 | 12.67% |
| XGBoost | 0.8445 | 0.8437 | 90439.27 | 421618.40 | 11.68% |
| LightGBM | 0.8734 | 0.8728 | 93672.77 | 380349.44 | 12.01% |
| Gradient Boosting | 0.8317 | 0.8308 | 121445.94 | 438621.86 | 15.04% |

### Final Best Model
The final best-performing pipeline was:
- KNN + MICE Imputation
- RFE 37 Feature Selection
- Bayesian Search Optimization
- LightGBM Regressor

| Metric | Result |
|---|---|
| R² Score | 0.9487 |
| Adjusted R² | 0.9484 |
| RMSE | 80120.32 |
| MAE | 51725.05 |
| MAPE | 10.72% 

The optimized LightGBM model achieves the best overall balance between prediction accuracy, generalization ability, and interpretability.

# Conclusion
The experimental results demonstrate that hyperparameter optimization significantly improves the performance of machine learning models for used car price prediction. Among the optimization methods evaluated, Bayesian search consistently produced superior parameter configurations and exhibited stronger predictive performance.

The final optimized LightGBM model successfully captured the complex nonlinear relationship between vehicle attributes and resale prices, while maintaining high interpretability through SHAP analysis.
