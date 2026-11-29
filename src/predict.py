import joblib
import pandas as pd

# Chargement du modèle et des encodeurs sauvegardés
model = joblib.load("model_rf.pkl")
le_proto = joblib.load("encoder_proto.pkl")
le_event = joblib.load("encoder_event.pkl")

# Saisie des caractéristiques de l'événement à analyser
proto = input("Entrer le protocole (ex: TCP, UDP, ICMP) : ").strip().upper()
event_type = input("Entrer le type d'événement (ex: alert, flow, dns, stats) : ").strip().lower()

try:
    proto_encoded = le_proto.transform([proto])[0]
    event_encoded = le_event.transform([event_type])[0]

    X_new = pd.DataFrame(
        [[proto_encoded, event_encoded]],
        columns=["proto", "event_type"]
    )
    prediction = model.predict(X_new)[0]

    print(f"Résultat de la prédiction : {prediction.upper()}")
except ValueError as e:
    print(f"Erreur : valeur inconnue lors de l'entraînement ({e}).")
