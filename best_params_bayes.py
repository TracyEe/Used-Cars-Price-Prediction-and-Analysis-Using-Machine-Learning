# best_params_bayes.py
# Best hyperparameters from PS3 BayesSearchCV optimization

best_params_bayes = {
    'Random Forest': {
        'bootstrap': True,
        'max_depth': None,
        'max_features': None,
        'min_samples_leaf': 1,
        'min_samples_split': 4,
        'n_estimators': 738
    },
    
    'LightGBM': {
        'colsample_bytree': 0.6,
        'learning_rate': 0.05223818629821877,
        'max_depth': 10,
        'min_child_samples': 100,
        'n_estimators': 904,
        'num_leaves': 31,
        'reg_alpha': 0.001,
        'reg_lambda': 10.0,
        'subsample': 1.0
    },
    
    'XGBoost': {
        'colsample_bytree': 0.5,
        'gamma': 0.0,
        'learning_rate': 0.0257997442275888,
        'max_depth': 7,
        'min_child_weight': 10,
        'n_estimators': 1180,
        'reg_alpha': 0.001,
        'reg_lambda': 0.05742890076838268,
        'subsample': 0.6424622641318206
    },
    
    'Gradient Boosting': {
        'learning_rate': 0.037070872208668476,
        'max_depth': 6,
        'max_features': 'sqrt',
        'min_samples_leaf': 1,
        'min_samples_split': 20,
        'n_estimators': 2000,
        'subsample': 1.0
    }
}
