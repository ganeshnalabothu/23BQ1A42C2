import requests

url = "http://4.224.186.213/evaluation-service/auth"

payload = {
    "email": "ganeshnalabothu@gmail.com",
    "name": "nalabothu ganesh",
    "rollNo": "23bq1a42c2",
    "accessCode": "QQdEYy",
    "clientID": "9bbda3d1-401f-4deb-a651-665fbfcb8ba1",
    "clientSecret": "pqZZKyVmVJSDusCV"
}

response = requests.post(url, json=payload)

print(response.status_code)
print(response.json())