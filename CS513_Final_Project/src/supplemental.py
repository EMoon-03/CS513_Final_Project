"""Additional team experiments and diagnostics on the shared building split."""

import ast
import json

import numpy as np
import pandas as pd
from sklearn.ensemble import AdaBoostClassifier, RandomForestClassifier
from sklearn.metrics import precision_recall_curve, roc_auc_score
from sklearn.model_selection import cross_val_predict
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline

import config
from src import evaluate, prep


FULL_FEATURES = "3_plus_violations"


def run_additional_models(df):
    """Run the single-layer network and AdaBoost from the team deck."""
    evaluate.run_feature_steps(
        "Perceptron (logistic output)",
        MLPClassifier(hidden_layer_sizes=(), early_stopping=True, max_iter=300,
                      random_state=config.SEED),
        {"alpha": [1e-4, 1e-2]}, kind="scaled", df=df,
    )
    evaluate.run_feature_steps(
        "AdaBoost", AdaBoostClassifier(random_state=config.SEED),
        {"n_estimators": [25, 50, 100, 200, 400], "learning_rate": [0.5, 1.0]},
        kind="plain", df=df,
    )


def knn_diagnostics(X_train, y_train, X_test, y_test, neighbors):
    aucs = {}
    scaled_euclidean = {}
    for label, kind, distance in (
        ("euclidean_scaled", "scaled", 2),
        ("euclidean_unscaled", "plain", 2),
        ("manhattan_scaled", "scaled", 1),
    ):
        model = make_pipeline(
            prep.make_preprocessor(X_train, kind),
            KNeighborsClassifier(n_neighbors=neighbors, weights="distance", p=distance),
        )
        model.fit(X_train, y_train)
        scores = model.predict_proba(X_test)[:, 1]
        aucs[label] = float(roc_auc_score(y_test, scores))
        if label == "euclidean_scaled":
            budget = int(np.ceil(0.20 * len(scores)))
            selected = np.argsort(-scores, kind="stable")[:budget]
            example = model[0].transform(X_test.iloc[[int(np.argmax(scores))]])
            nearest = model[1].kneighbors(example, n_neighbors=5, return_distance=False)[0]
            scaled_euclidean = {
                "recall_at_top_20pct": float(y_test.iloc[selected].sum() / y_test.sum()),
                "unsafe_among_five_nearest_for_highest_score": int(y_train.iloc[nearest].sum()),
            }
    return {"n_neighbors": neighbors, "roc_auc": aucs, "euclidean_scaled": scaled_euclidean}


def forest_diagnostics(train, test, columns, parameters):
    X_train, X_test = train[columns], test[columns]
    y_train, y_test = train[prep.LABEL], test[prep.LABEL]
    forest = make_pipeline(
        prep.make_preprocessor(X_train, "plain"),
        RandomForestClassifier(n_estimators=200, random_state=config.SEED, **parameters),
    )
    oof_scores = cross_val_predict(
        forest, X_train, y_train, groups=train[prep.GROUP],
        cv=prep.cv_folds(), method="predict_proba", n_jobs=config.CV_JOBS,
    )[:, 1]
    precisions, recalls, thresholds = precision_recall_curve(y_train, oof_scores)
    candidates = np.flatnonzero(recalls[:-1] >= 0.80)
    threshold = float(thresholds[candidates[np.argmax(precisions[candidates])]])

    forest.fit(X_train, y_train)
    scores = forest.predict_proba(X_test)[:, 1]
    flagged = scores >= threshold
    result = evaluate.score(y_test, flagged, scores)
    diagnostics = {
        "threshold": threshold,
        "test_recall": float(result["recall"]),
        "test_precision": float(result["precision"]),
        "test_flagged_share": float(flagged.mean()),
        "test_roc_auc": float(result["roc_auc"]),
    }

    import shap

    transform, model = forest.steps[0][1], forest.steps[1][1]
    sample = X_test.sample(min(500, len(X_test)), random_state=config.SEED)
    values = shap.TreeExplainer(model)(transform.transform(sample)).values
    mean_absolute_shap = np.abs(values[:, :, 1]).mean(axis=0)
    diagnostics["top_mean_absolute_shap"] = str(
        transform.get_feature_names_out()[np.argmax(mean_absolute_shap)]
    )
    return diagnostics


def run_diagnostics(df):
    # Use the selected parameters in the comparison table. The diagnostic
    # variants are reported separately from the primary model scores.
    table = pd.read_csv(config.COMPARISON_PATH)
    full = table[table["step"].eq(FULL_FEATURES)].set_index("model")
    forest_params = ast.literal_eval(full.loc["Random Forest", "best_params"])
    knn_params = ast.literal_eval(full.loc["kNN (distance-weighted)", "best_params"])
    train, test = prep.split_by_building(df)
    columns = prep.feature_columns(df, FULL_FEATURES)
    result = {
        "knn": knn_diagnostics(
            train[columns], train[prep.LABEL], test[columns], test[prep.LABEL],
            knn_params["n_neighbors"],
        ),
        "random_forest_refit": forest_diagnostics(train, test, columns, forest_params),
    }
    path = config.RESULTS_DIR / "supplemental_diagnostics.json"
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {path}")


def main():
    df = prep.load_table()
    run_additional_models(df)
    run_diagnostics(df)


if __name__ == "__main__":
    main()
