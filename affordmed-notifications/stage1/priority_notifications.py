import requests
from datetime import datetime
TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJNYXBDbGFpbXMiOnsiYXVkIjoiaHR0cDovLzIwLjI0NC41Ni4xNDQvZXZhbHVhdGlvbi1zZXJ2aWNlIiwiZW1haWwiOiJnYW5lc2huYWxhYm90aHVAZ21haWwuY29tIiwiZXhwIjoxNzgwNjM5MDg5LCJpYXQiOjE3ODA2MzgxODksImlzcyI6IkFmZm9yZCBNZWRpY2FsIFRlY2hub2xvZ2llcyBQcml2YXRlIExpbWl0ZWQiLCJqdGkiOiIzNDhiZjkxZS0xNDgxLTQ4MzMtYTZkYi00ZTlmZmUwNzFkNDEiLCJsb2NhbGUiOiJlbi1JTiIsIm5hbWUiOiJuYWxhYm90aHUgZ2FuZXNoIiwic3ViIjoiOWJiZGEzZDEtNDAxZi00ZGViLWE2NTEtNjY1ZmJmY2I4YmExIn0sImVtYWlsIjoiZ2FuZXNobmFsYWJvdGh1QGdtYWlsLmNvbSIsIm5hbWUiOiJuYWxhYm90aHUgZ2FuZXNoIiwicm9sbE5vIjoiMjNicTFhNDJjMiIsImFjY2Vzc0NvZGUiOiJRUWRFWXkiLCJjbGllbnRJRCI6IjliYmRhM2QxLTQwMWYtNGRlYi1hNjUxLTY2NWZiZmNiOGJhMSIsImNsaWVudFNlY3JldCI6InBxWlpLeVZtVkpTRHVzQ1YifQ.rewurYuyw5dLKSRAN8JkvBKRq0Qur0_zVdCSNJWFgmA"


headers = {
    "Authorization": f"Bearer {TOKEN}"
}
API_URL = "http://4.224.186.213/evaluation-service/notifications"

priority_map = {
    "Placement": 3,
    "Result": 2,
    "Event": 1
}


def fetch_notifications():
    response = requests.get(
        API_URL,
        headers=headers
    )

    print("Status Code:", response.status_code)

    data = response.json()

    if response.status_code != 200:
        print(data)
        return []

    return data["notifications"]
def get_priority_score(notification):
    type_score = priority_map[notification["Type"]]
    time_score = datetime.strptime(notification["Timestamp"], "%Y-%m-%d %H:%M:%S")
    return (type_score, time_score)


def get_top_10_notifications(notifications):
    sorted_notifications = sorted(
        notifications,
        key=get_priority_score,
        reverse=True
    )
    return sorted_notifications[:10]


def display_notifications(notifications):
    print("Top 10 Priority Notifications")
    print("=" * 40)

    for index, notification in enumerate(notifications, start=1):
        print(f"{index}.")
        print(f"ID: {notification['ID']}")
        print(f"Type: {notification['Type']}")
        print(f"Message: {notification['Message']}")
        print(f"Timestamp: {notification['Timestamp']}")
        print("-" * 40)


notifications = fetch_notifications()
top_10_notifications = get_top_10_notifications(notifications)
display_notifications(top_10_notifications)