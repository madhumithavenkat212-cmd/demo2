import random
import pandas as pd
from datetime import datetime, timedelta


USERS = [
    "employee_01",
    "employee_02",
    "employee_03",
    "employee_04",
    "employee_05",
    "employee_06",
    "employee_07",
    "employee_08",
    "employee_09",
    "employee_10",
]

DEVICES = [
    "device_A",
    "device_B",
    "device_C",
    "device_D",
]

LOCATIONS = [
    "Chennai",
    "Bangalore",
    "Hyderabad",
]


def generate_normal_event(user):
    """
    Generate a normal login event.
    """

    hour = random.randint(9, 18)

    return {
        "user": user,
        "hour": hour,
        "day": random.randint(0, 4),
        "device_known": 1,
        "location_known": 1,
        "ip_risk": round(random.uniform(0.01, 0.20), 2),
        "failed_attempts": random.randint(0, 1),
        "session_duration": random.randint(20, 90),
    }


def generate_anomaly_event(user):
    """
    Generate a suspicious login event.
    """

    hour = random.choice([
        random.randint(0, 5),
        random.randint(22, 23)
    ])

    return {
        "user": user,
        "hour": hour,
        "day": random.randint(5, 6),
        "device_known": 0,
        "location_known": 0,
        "ip_risk": round(random.uniform(0.70, 1.00), 2),
        "failed_attempts": random.randint(2, 5),
        "session_duration": random.randint(1, 10),
    }


def generate_dataset(number_of_events=500):
    """
    Generate a complete synthetic security dataset.
    """

    events = []

    for _ in range(number_of_events):

        user = random.choice(USERS)

        # Around 85% normal activity
        # Around 15% anomalous activity
        if random.random() < 0.85:
            event = generate_normal_event(user)
        else:
            event = generate_anomaly_event(user)

        events.append(event)

    return pd.DataFrame(events)


if __name__ == "__main__":

    data = generate_dataset(500)

    print("\n======================================")
    print("     ANOMALY-X SECURITY DATA ENGINE")
    print("======================================\n")

    print(data.head(10))

    print("\nTotal Events:", len(data))

    print("\nDataset Statistics:")
    print(data.describe())

    data.to_csv("security_events.csv", index=False)

    print("\n✓ Dataset created successfully!")
    print("✓ File: security_events.csv")