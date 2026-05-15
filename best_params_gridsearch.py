best_rf_grid_params = {
    "max_depth": 15,
    "max_features": "sqrt",
    "min_samples_leaf": 1,
    "min_samples_split": 2,
    "n_estimators": 300
}

best_lgbm_grid_params = {
    "colsample_bytree": 0.8,
    "learning_rate": 0.1,
    "max_depth": -1,
    "min_child_samples": 30,
    "n_estimators": 300,
    "num_leaves": 50,
    "subsample": 0.8
}

best_xgb_grid_params = {
    "colsample_bytree": 0.8,
    "learning_rate": 0.1,
    "max_depth": 6,
    "min_child_weight": 3,
    "n_estimators": 400,
    "reg_alpha": 0.1,
    "reg_lambda": 2,
    "subsample": 1.0
}

best_gbr_grid_params = {
    "learning_rate": 0.1,
    "max_depth": 4,
    "max_features": None,
    "min_samples_leaf": 1,
    "min_samples_split": 2,
    "n_estimators": 400,
    "subsample": 1.0
}
