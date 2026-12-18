import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from src.datafetcher import df


async def extra_tree_classifier_runner():
    # 1. Prepare features (X) and target (y)
    X = df.drop(columns=["customer_id", "churn_90d"])
    y = df["churn_90d"]
    print("Extra Trees Classifier model runner started.")
    # 2.split the dataset into training and testing sets 
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # 3. Build preprocessing + model pipeline
    cat_cols = X.select_dtypes(include=["object", "string"]).columns
    num_cols = X.select_dtypes(exclude=["object", "string"]).columns

    # 4. Preprocessing
    preprocessor = ColumnTransformer([
        ("num", StandardScaler(), num_cols),
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
    ])

    # 5. Model pipeline
    model = Pipeline([
        ("preprocessor", preprocessor),
        # if default ExtraTreesClassifier to be used.
        ("classifier", ExtraTreesClassifier(n_estimators=100, random_state=42, stratify=y)),
        # if balanced to be used, set class_weight to "balanced" in ExtraTreesClassifier
        # ("classifier", ExtraTreesClassifier(n_estimators=100, class_weight="balanced", random_state=42))
    ])

    # 6. Train & Predict
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    # 7. Get predicted probabilities for the positive class
    probs = model.predict_proba(X_test)[:, 1]
    print("Extra Trees Classifier completed successfully.")

    # 8. Group probabilities into risk buckets
    risk_buckets = pd.cut(
        probs,
        bins=[0, 0.4, 0.8, 1.0],
        labels=["Low Risk", "Medium Risk", "High Risk"],
        include_lowest=True,
    )

    # 9. Calculate and return metrics
    return {
        "accuracy_percentage": accuracy_score(y_test, preds) * 100,
        "precision": precision_score(y_test, preds),
        "recall": recall_score(y_test, preds),
        "f1_score": f1_score(y_test, preds),
        "roc_auc": roc_auc_score(y_test, probs),
        "pr_auc": average_precision_score(y_test, probs),
        "risk_buckets": risk_buckets.value_counts().to_dict(),
    }

