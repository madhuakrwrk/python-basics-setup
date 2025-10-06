"""
Binary classification using scikit-learn pipeline and GridSearchCV.
"""
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report

if __name__ == "__main__":
    X, y = load_breast_cancer(return_X_y=True, as_frame=True)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=0)

    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("clf", LogisticRegression(max_iter=500))
    ])

    param_grid = {"clf__C": [0.1, 1.0, 10.0]}
    search = GridSearchCV(pipe, param_grid, cv=5, n_jobs=-1)
    search.fit(X_train, y_train)

    print(f"Best Parameters: {search.best_params_}")
    print(f"Accuracy: {accuracy_score(y_test, search.best_estimator_.predict(X_test)):.3f}")
    print(classification_report(y_test, search.best_estimator_.predict(X_test)))
