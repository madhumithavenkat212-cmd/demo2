from plyer import notification

notification.notify(
    title="ANOMALY-X TEST",
    message="🚨 Desktop notification is working!",
    app_name="ANOMALY-X",
    timeout=10
)

print("Notification command executed")