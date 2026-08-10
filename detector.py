import pandas as pd
import numpy as np

from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler


class AnomalyDetector:

    def __init__(self):

        # AI model
        self.model = IsolationForest(
            n_estimators=200,
            contamination=0.15,
            random_state=42
        )

        # Feature scaler
        self.scaler = StandardScaler()

        self.features = [
            "hour",
            "day",
            "device_known",
            "location_known",
            "ip_risk",
            "failed_attempts",
            "session_duration"
        ]

        self.trained = False

    # -----------------------------------
    # TRAIN AI
    # -----------------------------------

    def train(self, data):

        X = data[self.features]

        # Normalize features
        X_scaled = self.scaler.fit_transform(X)

        # Train Isolation Forest
        self.model.fit(X_scaled)

        self.trained = True

    # -----------------------------------
    # ANALYZE EVENTS
    # -----------------------------------

    def analyze(self, data):

        if not self.trained:
            raise Exception("AI model is not trained yet.")

        X = data[self.features]

        X_scaled = self.scaler.transform(X)

        # Prediction
        predictions = self.model.predict(X_scaled)

        # Anomaly score
        raw_scores = self.model.decision_function(X_scaled)

        results = data.copy()

        results["prediction"] = predictions
        results["raw_score"] = raw_scores

        # Convert model score into 0-100 risk score
        results["risk_score"] = (
            50 - (raw_scores * 100)
        ).clip(0, 100).round(1)

        # Risk classification
        results["risk_level"] = results["risk_score"].apply(
            self.get_risk_level
        )

        return results

    # -----------------------------------
    # RISK LEVEL
    # -----------------------------------

    @staticmethod
    def get_risk_level(score):

        if score < 30:
            return "NORMAL"

        elif score < 60:
            return "LOW"

        elif score < 80:
            return "HIGH"

        else:
            return "CRITICAL"


# ==========================================
# TEST THE AI ENGINE
# ==========================================

if __name__ == "__main__":

    print("\n======================================")
    print("       ANOMALY-X AI ENGINE")
    print("======================================\n")

    # Load dataset
    data = pd.read_csv("security_events.csv")

    print("✓ Dataset loaded")
    print("✓ Events:", len(data))

    # Create detector
    detector = AnomalyDetector()

    # Train AI
    print("\nTraining Isolation Forest...")

    detector.train(data)

    print("✓ AI model trained successfully")

    # Analyze events
    results = detector.analyze(data)

    print("\n======================================")
    print("          AI ANALYSIS RESULTS")
    print("======================================\n")

    print(
        results[
            [
                "user",
                "hour",
                "ip_risk",
                "failed_attempts",
                "risk_score",
                "risk_level"
            ]
        ].head(20).to_string(index=False)
    )

    # Statistics
    print("\n======================================")
    print("          THREAT SUMMARY")
    print("======================================\n")

    print(
        results["risk_level"]
        .value_counts()
    )