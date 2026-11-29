import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("dataset_clean.csv")

# Encodage des variables catégorielles
le_proto = LabelEncoder()
le_event = LabelEncoder()

df["proto"] = le_proto.fit_transform(df["proto"])
df["event_type"] = le_event.fit_transform(df["event_type"])

X = df[["proto", "event_type"]]
y = df["label"]

# Division entraînement (70%) / test (30%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Entraînement du modèle Random Forest
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Évaluation
y_pred = model.predict(X_test)
print("Accuracy :", accuracy_score(y_test, y_pred))

# Sauvegarde du modèle et des encodeurs
joblib.dump(model, "model_rf.pkl")
joblib.dump(le_proto, "encoder_proto.pkl")
joblib.dump(le_event, "encoder_event.pkl")
print("Modèle et encodeurs sauvegardés avec succès.")
