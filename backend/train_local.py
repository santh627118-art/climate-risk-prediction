import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
from xgboost import XGBClassifier

print("Loading data...")
df = pd.read_csv('datasets/processed/maharashtra_climate_risk.csv')

FEATURES = [
    'avg_temp', 'max_temp', 'min_temp',
    'avg_rain', 'rain_std', 'total_rain',
    'avg_humidity', 'avg_wind'
]

X = df[FEATURES]
y = df['climate_risk_category']

le = LabelEncoder()
y_enc = le.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(
    X, y_enc, test_size=0.2, random_state=42, stratify=y_enc
)

print("Training XGBoost...")
model = XGBClassifier(
    n_estimators=200,
    max_depth=6,
    learning_rate=0.1,
    random_state=42,
    n_jobs=-1,
    eval_metric='mlogloss'
)
model.fit(X_train, y_train)

acc = accuracy_score(y_test, model.predict(X_test))
print(f"Accuracy: {acc:.4f}")

print("Saving model...")
joblib.dump(model, 'models/climate_risk_model.pkl')
joblib.dump(le, 'models/climate_risk_label_encoder.pkl')
print("✅ Saved: models/climate_risk_model.pkl")
print("✅ Saved: models/climate_risk_label_encoder.pkl")