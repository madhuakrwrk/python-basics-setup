"""
Diabetes dataset regression example using scikit-learn.
"""
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.metrics import r2_score, mean_absolute_error
from sklearn.pipeline import Pipeline

if __name__ == "__main__":
    X, y = load_diabetes(return_X_y=True, as_frame=True)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = Pipeline([
        ("scaler", StandardScaler()),
        ("regressor", Ridge(alpha=1.0))
    ])
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    print(f"R² Score: {r2_score(y_test, y_pred):.3f}")
    print(f"Mean Absolute Error: {mean_absolute_error(y_test, y_pred):.3f}")
